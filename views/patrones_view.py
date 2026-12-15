import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_patron", "ID Patrón", True),
    ("codigo", "Código", False),
    ("id_prenda", "ID Prenda", False),
    ("version", "Versión", False),
    ("descripcion", "Descripción", False),
    ("archivo_digital", "Archivo Digital", False),
    ("fecha_creacion", "Fecha Creación", False),
    ("modificaciones", "Modificaciones", False),
    ("observaciones", "Observaciones", False),
]


class PatronView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE PATRONES", "LISTA DE PATRONES", FIELDS)
