# Sistema de automatización y gestión de dispositivos de red

## 1. Nombre del sistema

**Sistema de automatización y gestión de dispositivos de red.**

## 2. Problema que busca resolver

La administración de dispositivos de red puede resultar complicada cuando la información se registra manualmente y no existe un medio centralizado para consultarla y actualizarla. Esto puede ocasionar desorganización, pérdida de información y dificultades para mantener un control de los equipos.

El sistema busca solucionar este problema mediante una herramienta que permite administrar los dispositivos de red de forma organizada.

## 3. Objetivo general

Desarrollar un sistema basado en Python y una API REST que permita registrar, consultar, actualizar y eliminar información de dispositivos de red, facilitando su administración y almacenamiento mediante archivos JSON.

## 4. Arquitectura y componentes

El sistema utiliza una arquitectura cliente-servidor. El cliente realiza solicitudes HTTP a la API REST desarrollada con Flask, que procesa las operaciones y consulta o modifica la información almacenada en un archivo JSON.

Sus principales componentes son:

- **Cliente:** herramienta que envía solicitudes a la API, como Postman.
- **API REST:** recibe y procesa las solicitudes HTTP.
- **Servidor Flask:** ejecuta la aplicación desarrollada en Python.
- **Almacenamiento JSON:** conserva los registros de los dispositivos.
- **Topología de red:** representa la organización y conexión de los dispositivos mediante GNS3.

## 5. Herramientas utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar la lógica del sistema.
- **Flask:** framework utilizado para crear la API REST.
- **JSON:** formato empleado para almacenar la información de los dispositivos.
- **GNS3:** herramienta para diseñar y representar la topología de red.
- **Postman:** herramienta para realizar y comprobar solicitudes a la API.
- **Visual Studio Code:** editor utilizado para desarrollar el proyecto.
- **Git y GitHub:** herramientas para el control de versiones y almacenamiento del código fuente.

## 6. Instrucciones de instalación y ejecución

### Requisitos previos

- Tener instalado Python.
- Tener instalado Visual Studio Code.
- Contar con el proyecto descargado o clonado desde GitHub.

### Instalación

1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Abrir una terminal dentro del proyecto.
3. Crear un entorno virtual:

```powershell
python -m venv .venv
```

4. Activar el entorno virtual:

```powershell
.venv\Scripts\Activate
```

5. Instalar Flask:

```powershell
python -m pip install Flask
```

Si el proyecto cuenta con el archivo `requirements.txt`, también se pueden instalar las dependencias mediante:

```powershell
python -m pip install -r requirements.txt
```

### Ejecución

Iniciar el servidor con el siguiente comando:

```powershell
python src/api/app.py
```

La API estará disponible en:

```text
http://127.0.0.1:5001
```

Se utiliza el puerto 5001 para evitar conflictos con el puerto 5000.

## 7. Descripción de los scripts y archivos principales

- **`src/api/app.py`:** contiene la aplicación Flask, define los endpoints de la API, procesa las solicitudes HTTP, valida los datos y ejecuta las operaciones CRUD.
- **`data/dispositivos.json`:** almacena la información de los dispositivos de red en formato JSON.
- **`src/gestion_datos.py`:** contiene funciones para cargar, buscar y validar información de los dispositivos.
- **`tests/test_gestion_datos.py`:** contiene pruebas unitarias para comprobar el funcionamiento de las funciones de gestión de datos.

## 8. Endpoints de la API

La API cuenta con los siguientes endpoints:

| Método HTTP | Endpoint | Función |
|---|---|---|
| GET | `/` | Comprueba el funcionamiento de la API. |
| GET | `/api/dispositivos` | Consulta todos los dispositivos registrados. |
| GET | `/api/dispositivos/<id>` | Consulta un dispositivo mediante su ID. |
| POST | `/api/dispositivos` | Registra un nuevo dispositivo. |
| PUT | `/api/dispositivos/<id>` | Actualiza la información de un dispositivo. |
| DELETE | `/api/dispositivos/<id>` | Elimina un dispositivo mediante su ID. |

## 9. Pruebas realizadas

Se utiliza Postman para comprobar el funcionamiento de los endpoints y verificar las operaciones CRUD.

Las pruebas contemplan:

1. Consultar todos los dispositivos.
2. Consultar un dispositivo mediante su ID.
3. Registrar un nuevo dispositivo.
4. Actualizar los datos de un dispositivo.
5. Eliminar un dispositivo.
6. Consultar un ID inexistente.
7. Enviar información con campos obligatorios incompletos.
8. Enviar información con formato JSON inválido.
9. Utilizar un método HTTP no permitido.

También se contemplan pruebas unitarias mediante `unittest` para comprobar las funciones de gestión y validación de datos.

## 10. Resultados y conclusiones

El desarrollo del sistema permitió implementar una API REST para administrar dispositivos de red mediante operaciones CRUD. Se estableció la comunicación entre las solicitudes HTTP y el almacenamiento de información en formato JSON.

Las pruebas permiten evaluar tanto las operaciones principales como el manejo de errores mediante códigos de respuesta HTTP.

En conclusión, el proyecto proporciona una solución básica para organizar y administrar dispositivos de red, aplicando conocimientos de programación en Python, servicios web, almacenamiento de datos, pruebas de software y administración de redes.