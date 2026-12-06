
import json
from pathlib import Path


def cargar_dispositivos(ruta):
    """
    Lee y devuelve la información almacenada en un archivo JSON.

    Parámetro:
        ruta: ubicación del archivo JSON.

    Retorna:
        Una lista con los dispositivos registrados.
    """
    ruta = Path(ruta)

    with ruta.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def buscar_dispositivo(dispositivos, identificador):
    """
    Busca un dispositivo mediante su identificador.

    Parámetros:
        dispositivos: lista de dispositivos.
        identificador: ID que se desea encontrar.

    Retorna:
        El dispositivo encontrado o None si no existe.
    """
    for dispositivo in dispositivos:
        if dispositivo["id"] == identificador:
            return dispositivo

    return None


def validar_dispositivo(dispositivo):
    """
    Comprueba que un dispositivo contenga los campos
    obligatorios y que sus valores sean cadenas no vacías.

    Retorna:
        True si la información es correcta.
        False si existen datos incorrectos.
    """

    if not isinstance(dispositivo, dict):
        return False

    campos = ["nombre", "tipo", "ip", "estado"]

    for campo in campos:
        if campo not in dispositivo:
            return False

        if not isinstance(dispositivo[campo], str):
            return False

        if not dispositivo[campo].strip():
            return False

    return True
