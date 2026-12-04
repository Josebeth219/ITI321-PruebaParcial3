""" ================================================================================================
Document.....: cls_articulo.py
Goals........: Clase Articulo (_id, titulo, descripcion, cuerpo, autor, fecha, comentarios)
================================================================================================"""
from datetime import datetime

from cls_documento import Documento
from cls_comentario import Comentario


class Articulo(Documento):
    def __init__(self, titulo, descripcion, cuerpo, autor, id=None, fecha=None, comentarios=None):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.cuerpo = cuerpo
        self.autor = autor
        self.fecha = fecha if fecha is not None else datetime.now()
        # Un artículo nuevo siempre inicia con el vector de comentarios vacío
        self.comentarios = comentarios if comentarios is not None else []

    # Valida el JSON recibido desde Postman
    @staticmethod
    def valido(datos):
        return Documento.campo_valido(datos, 'titulo') and \
               Documento.campo_valido(datos, 'descripcion') and \
               Documento.campo_valido(datos, 'cuerpo') and \
               Documento.campo_valido(datos, 'autor')

    # Crea un Articulo a partir del JSON recibido
    @classmethod
    def desde_json(cls, datos):
        return cls(datos['titulo'].strip(),
                   datos['descripcion'].strip(),
                   datos['cuerpo'].strip(),
                   datos['autor'].strip())

    # Crea un Articulo a partir de un documento de MongoDB
    @classmethod
    def desde_mongo(cls, doc):
        comentarios = [Comentario.desde_mongo(c) for c in doc['comentarios']]
        return cls(doc['titulo'], doc['descripcion'], doc['cuerpo'], doc['autor'],
                   doc['_id'], doc['fecha'], comentarios)

    def agregar_comentario(self, comentario):
        self.comentarios.append(comentario)

    # Diccionario que se guarda en MongoDB (fecha como datetime)
    def a_mongo(self):
        return {
            '_id': self.id,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'cuerpo': self.cuerpo,
            'autor': self.autor,
            'fecha': self.fecha,
            'comentarios': [c.a_mongo() for c in self.comentarios]
        }

    # Diccionario que se devuelve en el JSON (fecha como texto)
    def a_json(self):
        return {
            '_id': self.id,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'cuerpo': self.cuerpo,
            'autor': self.autor,
            'fecha': Documento.fecha_texto(self.fecha),
            'comentarios': [c.a_json() for c in self.comentarios]
        }
