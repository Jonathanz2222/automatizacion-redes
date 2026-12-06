
import json
from pathlib import Path
from flask import Flask, jsonify, request

from flask import Flask, jsonify, request

app = Flask(__name__)

@app.errorhandler(405)
def metodo_no_permitido(error):
    return jsonify({
        "error": "Metodo no permitido",
        "mensaje": "El metodo HTTP utilizado no esta permitido en este endpoint"
    }), 405

# Ubicacion del archivo JSON
RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)


# Cargar dispositivos desde JSON
def cargar_dispositivos():
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


# Guardar dispositivos en JSON
def guardar_dispositivos(dispositivos):
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(dispositivos, archivo, indent=4, ensure_ascii=False)


# Validar los datos recibidos
def validar_datos(datos):
    campos = ["nombre", "tipo", "ip", "estado"]

    if not isinstance(datos, dict):
        return False

    return all(
        isinstance(datos.get(campo), str) and datos[campo].strip()
        for campo in campos
    )


# GET: verificar API
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    })


# GET: consultar todos los dispositivos
@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


# GET: consultar un dispositivo por ID
@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200

    return jsonify({"error": "Dispositivo no encontrado"}), 404


# POST: registrar un dispositivo
@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    datos = request.get_json(silent=True)

    if not validar_datos(datos):
        return jsonify({
            "error": "Datos invalidos o campos obligatorios faltantes"
        }), 400

    dispositivos = cargar_dispositivos()

    nuevo_id = max(
        (dispositivo["id"] for dispositivo in dispositivos),
        default=0
    ) + 1

    nuevo_dispositivo = {
        "id": nuevo_id,
        "nombre": datos["nombre"],
        "tipo": datos["tipo"],
        "ip": datos["ip"],
        "estado": datos["estado"]
    }

    dispositivos.append(nuevo_dispositivo)
    guardar_dispositivos(dispositivos)

    return jsonify(nuevo_dispositivo), 201


# PUT: actualizar un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)

    if not validar_datos(datos):
        return jsonify({
            "error": "Datos invalidos o campos obligatorios faltantes"
        }), 400

    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivo.update({
                "nombre": datos["nombre"],
                "tipo": datos["tipo"],
                "ip": datos["ip"],
                "estado": datos["estado"]
            })

            guardar_dispositivos(dispositivos)
            return jsonify(dispositivo), 200

    return jsonify({"error": "Dispositivo no encontrado"}), 404


# DELETE: eliminar un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente",
                "dispositivo": dispositivo
            }), 200

    return jsonify({"error": "Dispositivo no encontrado"}), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
