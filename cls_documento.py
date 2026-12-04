""" ================================================================================================
Document.....: cls_documento.py
Goals........: Clase base con utilidades comunes para Articulo y Comentario
================================================================================================"""


class Documento:
    # Fórmula de fecha y hora del profesor
    FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"

    # Verifica que el campo exista en el JSON, sea String y no esté vacío
    @staticmethod
    def campo_valido(datos, campo):
        return isinstance(datos, dict) and \
               campo in datos and \
               isinstance(datos[campo], str) and \
               datos[campo].strip() != ''

    # En MongoDB la fecha se guarda como datetime (DateTime). La fórmula del profesor
    # (strftime) devuelve texto, por eso solo se usa para mostrar la fecha en el JSON.
    @staticmethod
    def fecha_texto(fecha):
        return fecha.strftime(Documento.FORMATO_FECHA)
