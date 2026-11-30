import asyncio
import getpass
import telnetlib3


# ==========================================
# CONFIGURACION DE LA TOPOLOGIA 3
# ==========================================

ROUTER_IP = "192.168.61.141"
TELNET_PORT = 23

NOMBRE_ROUTER = "R1"
INTERFAZ_ENLACE = "GigabitEthernet0/1"
IP_ENLACE = "192.168.10.1"
MASCARA_ENLACE = "255.255.255.0"

IP_R2_ENLACE = "192.168.10.10"


async def leer_hasta(reader, texto, timeout=15):
    """Espera hasta encontrar un texto en la respuesta Telnet."""
    return await asyncio.wait_for(
        reader.read_until(texto),
        timeout=timeout
    )


async def leer_prompt(reader, timeout=15):
    """Lee hasta encontrar el indicador de comandos del router."""
    resultado = ""

    while True:
        caracter = await asyncio.wait_for(reader.read(1), timeout=timeout)

        if not caracter:
            raise ConnectionError("El router cerro la conexion.")

        resultado += caracter

        if resultado.endswith("#") or resultado.endswith(">"):
            return resultado


async def enviar_comando(reader, writer, comando):
    """Envía un comando y espera la respuesta del router."""
    writer.write(comando + "\r\n")
    await writer.drain()

    respuesta = await leer_prompt(reader)
    print(f"\nR1# {comando}")
    print(respuesta)


async def automatizar_router():

    usuario = input("Usuario Telnet: ")
    contrasena = getpass.getpass("Contrasena Telnet: ")
    enable_password = getpass.getpass("Contrasena enable: ")

    reader = None
    writer = None

    try:
        print(f"\nConectando con R1 en {ROUTER_IP}...")

        reader, writer = await asyncio.wait_for(
            telnetlib3.open_connection(
                host=ROUTER_IP,
                port=TELNET_PORT,
                encoding="utf8"
            ),
            timeout=15
        )

        print("Conexion Telnet establecida.")

        # Autenticacion
        await leer_hasta(reader, "Username:")
        writer.write(usuario + "\r\n")
        await writer.drain()

        await leer_hasta(reader, "Password:")
        writer.write(contrasena + "\r\n")
        await writer.drain()

        prompt = await leer_prompt(reader)

        # Entrar al modo privilegiado si es necesario
        if prompt.endswith(">"):
            writer.write("enable\r\n")
            await writer.drain()

            await leer_hasta(reader, "Password:")
            writer.write(enable_password + "\r\n")
            await writer.drain()

            await leer_prompt(reader)

        print("Autenticacion correcta.")

        # Evitar paginacion
        await enviar_comando(reader, writer, "terminal length 0")

        # Configuracion del router
        await enviar_comando(reader, writer, "configure terminal")

        await enviar_comando(reader, writer, "hostname R1")

        await enviar_comando(reader, writer, "interface GigabitEthernet0/1")
        await enviar_comando(reader, writer, "ip address 192.168.10.1 255.255.255.0")
        await enviar_comando(reader, writer, "no shutdown")
        await enviar_comando(reader, writer, "exit")

        await enviar_comando(reader, writer, "interface GigabitEthernet0/2")
        await enviar_comando(reader, writer, "ip address 192.168.20.1 255.255.255.0")
        await enviar_comando(reader, writer, "no shutdown")
        await enviar_comando(reader, writer, "exit")

        await enviar_comando(reader, writer, "end")

        await enviar_comando(reader, writer, "show ip interface brief")
        await enviar_comando(reader, writer, "show ip route")
        await enviar_comando(reader, writer, "ping 192.168.10.10")
        await enviar_comando(reader, writer, "ping 192.168.20.10")
        await enviar_comando(reader, writer, "write memory")

        # Consultas y comprobaciones
        await enviar_comando(reader, writer, "show ip interface brief")
        await enviar_comando(reader, writer, f"ping {IP_R2_ENLACE}")

        # Guardar configuracion
        await enviar_comando(reader, writer, "write memory")

        print("\nAutomatizacion de R1 finalizada correctamente.")

    except Exception as error:
        print(f"\nError durante la automatizacion: {error}")

    finally:
        if writer is not None:
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass

        print("Conexion Telnet cerrada.")


if __name__ == "__main__":
    asyncio.run(automatizar_router())