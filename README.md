# Avance del proyecto integrador

## 1. Práctica 1: Mi estación de automatización de redes

**Estado:** Completada.

### Propósito

Configurar un entorno colaborativo e instalar las herramientas necesarias para la automatización de redes, documentando su instalación y verificación.

### Herramientas instaladas y configuración

- **Entorno de desarrollo:** Python 3, VS Code y un entorno virtual configurado.
- **Control de versiones y utilidades:** Git, con usuario y correo configurados, GitHub, Postman, OpenConnect y Docker.
- **Laboratorio virtual:** VMware Workstation Pro con la máquina virtual GNS3 VM integrada a GNS3 GUI.

### Verificación del entorno

Se verificó el correcto funcionamiento de:

- Python 3.
- Ejecuciones de código en VS Code mediante `hola_mundo.py`.
- Vinculación del repositorio con GitHub.
- Contenedores Docker.
- Integración de la GNS3 VM con GNS3 GUI.

---

## 2. Práctica 2: Construcción de la red simulada en GNS3

**Estado:** Completada.

### Infraestructura construida

- **Topología 1:** Red básica de Capa 2 compuesta por dos hosts virtuales (VPCS) conectados a través de un switch Ethernet básico.

- **Topología 2:** Red de laboratorio de Capa 3 estructurada con dos routers Cisco (IOSv) y un switch multicapa (IOSvL2).

- **Direccionamiento IP:** Asignación de direcciones IP estáticas en las interfaces de red de hosts y routers, así como en interfaces virtuales (VLAN 1 y Loopback 0).

- **Conectividad:** Verificación de conectividad de red punto a punto mediante pruebas de `ping` exitosas entre hosts y entre routers.

- **Protocolo de enrutamiento:** Habilitación y configuración del protocolo dinámico OSPF en el Área 0 entre los routers.

- **Verificación:** Validación de la vecindad OSPF mediante `show ip ospf neighbor` y análisis de la tabla de enrutamiento mediante `show ip route`.

### Próximo paso

Desarrollo e integración de scripts en Python, APIs y herramientas para la automatización de tareas sobre la infraestructura de red virtualizada.
===
## 3. Práctica 3: Primer programa de Python para representar información de dispositivos

**Estado:** Completada.

### Programa desarrollado

- **Representación de dispositivos:** Creación de diccionarios en Python para almacenar información de dos routers (R1 y R2) y un switch (SW1).

- **Información registrada:** Almacenamiento del nombre, tipo de dispositivo, dirección IP, dirección Loopback, interfaz, ubicación, marca y estado de funcionamiento.

- **Organización de datos:** Uso de una lista llamada `dispositivos` para agrupar los equipos y facilitar su procesamiento.

- **Procesamiento:** Implementación de un ciclo `for` para recorrer la lista y mostrar la información de cada dispositivo mediante `print()`.

- **Verificación de estado:** Uso de una condición `if/else` para distinguir entre dispositivos activos y fuera de servicio.

- **Función:** Creación de `mostrar_dispositivo()` para reutilizar las instrucciones de visualización y comprobación del estado de los equipos.

- **Pruebas:** Verificación del funcionamiento del programa, incluyendo la modificación temporal del estado de SW1 y la restauración de su valor original.

- **Documentación:** Registro del propósito, conceptos utilizados, dispositivos representados, evidencias, problemas y soluciones, y conclusión en `docs/practica-03/README.md`.

### Próximo paso

Desarrollo de programas en Python que permitan procesar información de la infraestructura de red, realizar consultas sobre dispositivos y avanzar hacia la automatización de tareas de administración y verificación de la red simulada en GNS3.


# Práctica 7-8: Gestión de datos, API REST y pruebas unitarias

## 1. Objetivo de la actividad

Organizar y representar información de dispositivos de red mediante estructuras de datos y formatos estandarizados, comprender los fundamentos de las API REST y diseñar los recursos y operaciones que utilizará el proyecto integrador.

También se implementan pruebas unitarias en Python para comprobar el funcionamiento de las funciones encargadas de leer, validar y consultar información.

## 2. Descripción de los datos utilizados

Para el desarrollo de la práctica se utilizó una infraestructura de red de laboratorio de ejemplo compuesta por cuatro dispositivos.

| ID | Nombre | Tipo | Dirección IP | Estado |
|---|---|---|---|---|
| 1 | Router-R1 | Router | 192.168.1.1 | Activo |
| 2 | Switch-S1 | Switch | 192.168.1.2 | Activo |
| 3 | PC-01 | Computadora | 192.168.1.10 | Activo |
| 4 | PC-02 | Computadora | 192.168.1.20 | Inactivo |

Los datos son ilustrativos y permiten desarrollar las funciones de gestión de información sin depender de una topología GNS3 previamente configurada.

## 3. Explicación de los formatos JSON, YAML y XML

### JSON

JSON es un formato ligero de intercambio de información que utiliza objetos y arreglos para organizar datos.

Su estructura permite almacenar información mediante pares clave-valor y facilita la comunicación entre diferentes aplicaciones.

### YAML

YAML es un formato de serialización de datos que utiliza indentación para organizar la información. Su sintaxis es sencilla y facilita la lectura de archivos de configuración.

### XML

XML es un lenguaje de marcado que organiza información mediante etiquetas. Permite representar estructuras jerárquicas y definir etiquetas personalizadas.

### Comparación

JSON es el formato seleccionado para el proyecto porque permite almacenar los dispositivos de manera estructurada y facilita su procesamiento desde Python.

## 4. Descripción de las funciones desarrolladas

Se desarrolló el archivo `gestion_datos.py`, que contiene tres funciones principales:

- `cargar_dispositivos(ruta)`: permite leer la información almacenada en un archivo JSON.
- `buscar_dispositivo(dispositivos, identificador)`: permite localizar un dispositivo mediante su identificador.
- `validar_dispositivo(dispositivo)`: comprueba que los campos obligatorios existan y contengan cadenas de texto no vacías.

Estas funciones permiten administrar la información de los dispositivos de manera organizada.

## 5. Explicación de las pruebas unitarias

Se utilizó el módulo `unittest` de Python para comprobar el comportamiento de las funciones desarrolladas.

Se implementaron ocho pruebas unitarias:

1. Búsqueda de un dispositivo existente.
2. Búsqueda de un dispositivo inexistente.
3. Validación de un dispositivo correcto.
4. Validación de un dispositivo incompleto.
5. Carga de información desde un archivo JSON.
6. Validación de un nombre vacío.
7. Validación de una dirección IP vacía.
8. Validación de un tipo de dato incorrecto.

Las pruebas permiten detectar errores y comprobar que las funciones producen los resultados esperados.

## 6. Comandos utilizados para ejecutar las pruebas

Desde la carpeta principal del repositorio se ejecutó:

```bash
python -m unittest discover -s tests -v
```

Este comando permite localizar y ejecutar las pruebas unitarias almacenadas en la carpeta `tests`.

## 7. Resultados obtenidos

Se realizaron ocho pruebas unitarias para comprobar la lectura, búsqueda y validación de los dispositivos.

El resultado esperado es que todas las pruebas finalicen correctamente y que la terminal muestre el mensaje `OK`.

La evidencia de ejecución se almacena en la carpeta `evidencias`.

## 8. Conceptos fundamentales de API REST

Una API es una interfaz que permite la comunicación entre diferentes aplicaciones.

REST es un estilo de arquitectura utilizado para diseñar servicios web que administran recursos mediante operaciones HTTP.

En el proyecto, los dispositivos de red representan los recursos que serán administrados.

Los métodos HTTP principales son:

- GET: consultar información.
- POST: registrar información.
- PUT: actualizar información.
- DELETE: eliminar información.

Los códigos de estado HTTP permiten conocer el resultado de cada solicitud.

## 9. Tabla de endpoints propuestos

| Método | Endpoint | Operación |
|---|---|---|
| GET | /api/dispositivos | Consultar todos los dispositivos. |
| GET | /api/dispositivos/1 | Consultar un dispositivo por ID. |
| POST | /api/dispositivos | Registrar un dispositivo. |
| PUT | /api/dispositivos/1 | Actualizar un dispositivo. |
| DELETE | /api/dispositivos/1 | Eliminar un dispositivo. |

### Respuestas HTTP propuestas

- 200: operación realizada correctamente.
- 201: dispositivo creado correctamente.
- 204: dispositivo eliminado correctamente.
- 400: información incorrecta.
- 404: dispositivo no encontrado.
- 500: error interno del servidor.

La implementación de los endpoints mediante Flask se realizará en una práctica posterior.

## 10. Conclusiones del equipo

La organización de los datos de los dispositivos mediante estructuras estandarizadas es importante porque permite almacenar, consultar y administrar la información de manera ordenada.

JSON ofrece ventajas para el intercambio de información debido a su estructura sencilla, legibilidad y compatibilidad con diferentes lenguajes de programación.

Una API permite la comunicación entre aplicaciones, mientras que REST establece un conjunto de principios para organizar los recursos y las operaciones de los servicios web.

Las pruebas unitarias son importantes porque permiten comprobar el funcionamiento de las funciones de manera independiente, identificar errores y verificar que los resultados sean correctos antes de integrar el código en una aplicación más grande.

Durante el desarrollo se consideran posibles problemas relacionados con datos incompletos, valores vacíos y tipos de datos incorrectos. Por ello, se implementaron pruebas que permiten verificar estos escenarios.

Comprobar las funciones antes de integrarlas facilita el mantenimiento del proyecto y reduce la posibilidad de que los errores afecten a otros componentes del sistema.
