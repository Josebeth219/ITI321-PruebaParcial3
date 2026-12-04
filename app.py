from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import secrets
import hashlib
from database import col_articulos

app = Flask(__name__)
CORS(app)


# Función token() para generar el _id único de cada artículo
def token():
    semilla = f"{secrets.token_hex(8)}-{datetime.now().timestamp()}"
    return hashlib.sha256(semilla.encode()).hexdigest()[:16]


# Fórmula para el registro de fechas y horas
def obtener_fecha_hora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# Ruta "Acerca de..." con datos de la estudiante
@app.route('/api/acerca', methods=['GET'])
def acerca_de():
    return jsonify({
        "curso": "ITI-321 - Programación II",
        "universidad": "Universidad Técnica Nacional (UTN) - Sede del Pacífico",
        "profesor": "Jorge Ruiz (york)",
        "estudiante": "Josebeth Lacayo Arroyo y Dorian Hernandez Saenz",
        "proyecto": "API-Rest de Gestión de Artículos y Comentarios con MongoDB",
        "fecha_consulta": obtener_fecha_hora()
    }), 200


# a. Agregar un artículo nuevo
@app.route('/api/articulos', methods=['POST'])
def agregar_articulo():
    datos = request.get_json()
    if not datos:
        return jsonify({"error": "Debe enviar un cuerpo JSON válido"}), 400

    requeridos = ["Titulo", "Descripcion", "Cuerpo", "Autor"]
    for campo in requeridos:
        if not datos.get(campo) or not str(datos.get(campo)).strip():
            return jsonify({"error": f"El campo '{campo}' es requerido"}), 400

    nuevo_articulo = {
        "_id": token(),
        "Titulo": str(datos["Titulo"]).strip(),
        "Descripcion": str(datos["Descripcion"]).strip(),
        "Cuerpo": str(datos["Cuerpo"]).strip(),
        "Autor": str(datos["Autor"]).strip(),
        "Fecha": obtener_fecha_hora(),
        "Comentarios": []
    }

    col_articulos.insert_one(nuevo_articulo)
    return jsonify({
        "mensaje": "Artículo creado correctamente",
        "articulo": nuevo_articulo
    }), 201


# b. Listar todos los artículos ordenados por fecha descendentemente
@app.route('/api/articulos', methods=['GET'])
def listar_articulos():
    articulos = list(col_articulos.find().sort("Fecha", -1))
    return jsonify(articulos), 200


# c. Listar un artículo en específico
@app.route('/api/articulos/<string:articulo_id>', methods=['GET'])
def obtener_articulo(articulo_id):
    articulo = col_articulos.find_one({"_id": articulo_id})
    if not articulo:
        return jsonify({"error": "Artículo no encontrado"}), 404
    return jsonify(articulo), 200


# d. Modificar solo el cuerpo del artículo
@app.route('/api/articulos/<string:articulo_id>', methods=['PUT'])
def modificar_cuerpo_articulo(articulo_id):
    datos = request.get_json()
    if not datos or not datos.get("Cuerpo") or not str(datos.get("Cuerpo")).strip():
        return jsonify({"error": "El campo 'Cuerpo' es requerido para actualizar"}), 400

    resultado = col_articulos.update_one(
        {"_id": articulo_id},
        {"$set": {"Cuerpo": str(datos["Cuerpo"]).strip()}}
    )

    if resultado.matched_count == 0:
        return jsonify({"error": "Artículo no encontrado"}), 404

    articulo_actualizado = col_articulos.find_one({"_id": articulo_id})
    return jsonify({
        "mensaje": "Cuerpo del artículo actualizado correctamente",
        "articulo": articulo_actualizado
    }), 200


# e. Borrar el artículo
@app.route('/api/articulos/<string:articulo_id>', methods=['DELETE'])
def borrar_articulo(articulo_id):
    resultado = col_articulos.delete_one({"_id": articulo_id})
    if resultado.deleted_count == 0:
        return jsonify({"error": "Artículo no encontrado"}), 404
    return jsonify({"mensaje": "Artículo eliminado correctamente"}), 200


# f. Agregar comentarios a un artículo
@app.route('/api/articulos/<string:articulo_id>/comentarios', methods=['POST'])
def agregar_comentario(articulo_id):
    articulo = col_articulos.find_one({"_id": articulo_id})
    if not articulo:
        return jsonify({"error": "Artículo no encontrado"}), 404

    datos = request.get_json()
    if not datos:
        return jsonify({"error": "Debe enviar un cuerpo JSON válido"}), 400

    if not datos.get("Autor") or not str(datos.get("Autor")).strip():
        return jsonify({"error": "El campo 'Autor' del comentario es requerido"}), 400
    if not datos.get("Comentario") or not str(datos.get("Comentario")).strip():
        return jsonify({"error": "El campo 'Comentario' es requerido"}), 400

    nuevo_comentario = {
        "Autor": str(datos["Autor"]).strip(),
        "Comentario": str(datos["Comentario"]).strip(),
        "Fecha": obtener_fecha_hora()
    }

    col_articulos.update_one(
        {"_id": articulo_id},
        {"$push": {"Comentarios": nuevo_comentario}}
    )

    articulo_actualizado = col_articulos.find_one({"_id": articulo_id})
    return jsonify({
        "mensaje": "Comentario agregado correctamente",
        "articulo": articulo_actualizado
    }), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)