import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_prenda_material", "ID Relación", True),
    ("id_prenda", "ID Prenda", False),
    ("id_material", "ID Material", False),
    ("cantidad", "Cantidad", False),
]


class PrendaMaterialView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN PRENDA - MATERIAL", "RELACIÓN PRENDA - MATERIAL", FIELDS)
