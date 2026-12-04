""" ================================================================================================
Document.....: cls_articulo_dao.py
Goals........: Clase ArticuloDAO: operaciones CRUD sobre la colección 'articulo' de MongoDB
================================================================================================"""
from cls_articulo import Articulo


class ArticuloDAO:
    # db: conexión devuelta por contextDB()
    # generar_id: función token() del profesor
    def __init__(self, db, generar_id):
        self.coleccion = db.articulo
        self.generar_id = generar_id

    # a. Agregar un artículo nuevo
    def crear(self, articulo):
        articulo.id = self.generar_id()
        self.coleccion.insert_one(articulo.a_mongo())
        return articulo

    # b. Listar todos los artículos ordenados por fecha descendente
    def listar(self):
        datos = self.coleccion.find().sort('fecha', -1)
        return [Articulo.desde_mongo(doc) for doc in datos]

    # c. Obtener un artículo específico (None si no existe)
    def obtener(self, articulo_id):
        doc = self.coleccion.find_one({'_id': {'$eq': articulo_id}})
        if doc is None:
            return None
        return Articulo.desde_mongo(doc)

    # d. Modificar solo el cuerpo (False si el artículo no existe)
    def modificar_cuerpo(self, articulo_id, cuerpo):
        resultado = self.coleccion.update_one({'_id': {'$eq': articulo_id}},
                                              {'$set': {'cuerpo': cuerpo}})
        return resultado.matched_count > 0

    # e. Borrar el artículo (False si no existe)
    def eliminar(self, articulo_id):
        resultado = self.coleccion.delete_one({'_id': {'$eq': articulo_id}})
        return resultado.deleted_count > 0

    # f. Agregar un comentario al artículo (False si no existe)
    def agregar_comentario(self, articulo_id, comentario):
        resultado = self.coleccion.update_one({'_id': {'$eq': articulo_id}},
                                              {'$push': {'comentarios': comentario.a_mongo()}})
        return resultado.matched_count > 0
