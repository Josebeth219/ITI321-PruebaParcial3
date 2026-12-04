""" ================================================================================================
Document.....: cls_comentario.py
Goals........: Clase Comentario (comentario, autor, fecha)
================================================================================================"""
from datetime import datetime

from cls_documento import Documento


class Comentario(Documento):
    def __init__(self, comentario, autor, fecha=None):
        self.comentario = comentario
        self.autor = autor
        self.fecha = fecha if fecha is not None else datetime.now()

    # Valida el JSON recibido desde Postman
    @staticmethod
    def valido(datos):
        return Documento.campo_valido(datos, 'comentario') and \
               Documento.campo_valido(datos, 'autor')

    # Crea un Comentario a partir del JSON recibido
    @classmethod
    def desde_json(cls, datos):
        return cls(datos['comentario'].strip(), datos['autor'].strip())

    # Crea un Comentario a partir de un documento de MongoDB
    @classmethod
    def desde_mongo(cls, doc):
        return cls(doc['comentario'], doc['autor'], doc['fecha'])

    # Diccionario que se guarda en MongoDB (fecha como datetime)
    def a_mongo(self):
        return {
            'comentario': self.comentario,
            'autor': self.autor,
            'fecha': self.fecha
        }

    # Diccionario que se devuelve en el JSON (fecha como texto)
    def a_json(self):
        return {
            'comentario': self.comentario,
            'autor': self.autor,
            'fecha': Documento.fecha_texto(self.fecha)
        }
