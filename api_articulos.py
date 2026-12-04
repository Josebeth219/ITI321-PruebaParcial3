""" ================================================================================================
Institute....: Universidad Técnica Nacional
Campus.......: Pacífico
Career.......: Tecnologías de Información
Period.......: 3-2026
Document.....: api_articulos.py
Goals........: API service for articles management, using MongoDB and Flask libraries
                 - Create article
                 - List articles (sorted by date, descending) / list one article
                 - Update article body
                 - Delete article
                 - Add comments to an article
Professor....: Jorge Ruiz (york)
Student......: Josebeth Lacayo Arroyo / Dorian Hernandez Saenz
================================================================================================"""
# -------------------------------------------------------
# Import libraries API service support
# -------------------------------------------------------
from datetime import datetime
import random

from flask import Flask, jsonify, abort, make_response, request
from flask_cors import CORS

from cls_documento import Documento
from cls_articulo import Articulo
from cls_comentario import Comentario
from cls_articulo_dao import ArticuloDAO


# -------------------------------------------------------
# Create flask application
# -------------------------------------------------------
app = Flask(__name__)
CORS(app)

# -------------------------------------------------------
# Make the WSGI interface available at the top level so
# fastcgi can get it.
# -------------------------------------------------------
wsgi_app = app.wsgi_app

# -------------------------------------------------------
# Create connection with MongoDB
# -------------------------------------------------------
from pymongo import MongoClient

def contextDB():
    # MongoDB local SIN autenticación:
    conex = MongoClient(host=['127.0.0.1:27017'])
    # MongoDB local CON autenticación (como en api_data.py): comente la línea
    # anterior y descomente esta, con su usuario y clave.
    # conex = MongoClient(host=['127.0.0.1:27017'], username='admin', password='su_clave')
    conexDB = conex.articulosdb
    return conexDB


# -------------------------------------------------------
# Create local API functions
# -------------------------------------------------------
# Misma función token() del profesor (api_data.py), sin cambios
def token():
    ahora = datetime.now()
    antes = datetime.strptime("1970-01-01", "%Y-%m-%d")
    return str(hex(abs((ahora - antes).seconds) * random.randrange(10000000)).split('x')[-1]).upper()


# -------------------------------------------------------
# Error control, httpRequest rules
# -------------------------------------------------------
@app.errorhandler(400)
def bad_request(error):
    return make_response(jsonify({'error': 'Bad request....!'}), 400)

@app.errorhandler(401)
def unauthorized(error):
    return make_response(jsonify({'error': 'Unauthorized....!'}), 401)

@app.errorhandler(403)
def forbiden(error):
    return make_response(jsonify({'error': 'Forbidden....!'}), 403)

@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found....!'}), 404)

@app.errorhandler(500)
def server_error(error):
    return make_response(jsonify({'error': 'Internal Server Error....!'}), 500)


# --------------------------------------------------
# Create routes and article control functions
# --------------------------------------------------
# About...
@app.route('/acerca', methods=['GET'])
def acerca():
    data = {
        'acerca': {
            'curso': 'ITI-321 Programación II',
            'universidad': 'Universidad Técnica Nacional - Sede del Pacífico',
            'profesor': 'Jorge Ruiz (york)',
            'estudiantes': 'Josebeth Lacayo Arroyo / Dorian Hernandez Saenz',
            'proyecto': 'API-Rest de artículos y comentarios con Flask y MongoDB',
            'fecha': Documento.fecha_texto(datetime.now())
        }
    }
    return jsonify(data), 200


# a. Create a new article
@app.route('/articulos', methods=['POST'])
def create_articulo():
    datos = request.get_json(silent=True)
    if not Articulo.valido(datos):
        abort(400)

    articulo = Articulo.desde_json(datos)
    try:
        dao = ArticuloDAO(contextDB(), token)
        dao.crear(articulo)
    except Exception as expc:
        print(expc)
        abort(500)
    return jsonify({'articulo': articulo.a_json()}), 201


# b. Retrieve all articles, sorted by date descending
@app.route('/articulos', methods=['GET'])
def get_articulos():
    try:
        dao = ArticuloDAO(contextDB(), token)
        articulos = dao.listar()
    except Exception as expc:
        print(expc)
        abort(500)
    return jsonify({'articulos': [a.a_json() for a in articulos]}), 200


# c. Retrieve a specific article
@app.route('/articulos/<string:articulo_id>', methods=['GET'])
def get_articulo(articulo_id):
    try:
        dao = ArticuloDAO(contextDB(), token)
        articulo = dao.obtener(articulo_id)
    except Exception as expc:
        print(expc)
        abort(500)

    if articulo is None:
        abort(404)
    return jsonify({'articulo': articulo.a_json()}), 200


# d. Update ONLY the body of a specific article
@app.route('/articulos/<string:articulo_id>', methods=['PUT'])
def update_articulo(articulo_id):
    datos = request.get_json(silent=True)
    if not Documento.campo_valido(datos, 'cuerpo'):
        abort(400)

    try:
        dao = ArticuloDAO(contextDB(), token)
        existe = dao.modificar_cuerpo(articulo_id, datos['cuerpo'].strip())
    except Exception as expc:
        print(expc)
        abort(500)

    if not existe:
        abort(404)
    return jsonify({'modified': True}), 200


# e. Delete a specific article
@app.route('/articulos/<string:articulo_id>', methods=['DELETE'])
def delete_articulo(articulo_id):
    try:
        dao = ArticuloDAO(contextDB(), token)
        existe = dao.eliminar(articulo_id)
    except Exception as expc:
        print(expc)
        abort(500)

    if not existe:
        abort(404)
    return jsonify({'deleted': True}), 200


# f. Add a comment to a specific article
@app.route('/articulos/<string:articulo_id>/comentarios', methods=['POST'])
def create_comentario(articulo_id):
    datos = request.get_json(silent=True)
    if not Comentario.valido(datos):
        abort(400)

    comentario = Comentario.desde_json(datos)
    try:
        dao = ArticuloDAO(contextDB(), token)
        existe = dao.agregar_comentario(articulo_id, comentario)
    except Exception as expc:
        print(expc)
        abort(500)

    if not existe:
        abort(404)
    return jsonify({'comentario': comentario.a_json()}), 201


if __name__ == '__main__':
    HOST = '0.0.0.0'
    PORT = 5000
    app.run(host=HOST, port=PORT, debug=True)
