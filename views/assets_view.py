import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("AssetID", "ID Asset", True),
    ("NombreArchivo", "Nombre Archivo", False),
    ("TipoArchivo", "Tipo Archivo", False),
    ("Categoria", "Categoría", False),
    ("RutaArchivo", "Ruta Archivo", False),
    ("TamanoKB", "Tamaño (KB)", False),
    ("FechaCarga", "Fecha Carga", True),
    ("Descripcion", "Descripción", False),
    ("Estado", "Estado", False),
]


class AssetView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE ASSETS", "LISTA DE ASSETS MULTIMEDIA", FIELDS, {"Categoria": ["LOGO", "PRENDA", "DISENADOR", "COLECCION", "MATERIAL", "FACTURA", "OTRO"], "Estado": ["ACTIVO", "INACTIVO"]})
