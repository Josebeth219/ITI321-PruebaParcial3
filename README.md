### API REST de artículos y comentarios (ITI-321 Programación II)
Flask + PyMongo + MongoDB, organizada por clases.

#### Archivos
- api_articulos.py     Flask, contextDB(), token(), errores y rutas
- cls_documento.py     Clase base Documento (validación de campos y fecha)
- cls_comentario.py    Clase Comentario(Documento)
- cls_articulo.py      Clase Articulo(Documento)
- cls_articulo_dao.py  Clase ArticuloDAO (operaciones sobre MongoDB)

#### Entorno (nota josebeth instalar desde powershell dentro de la carpeta del examen03)
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python api_articulos.py
```

#### Rutas
- GET    /acerca
- POST   /articulos
- GET    /articulos
- GET    /articulos/<id>
- PUT    /articulos/<id>              (solo cuerpo)
- DELETE /articulos/<id>
- POST   /articulos/<id>/comentarios
