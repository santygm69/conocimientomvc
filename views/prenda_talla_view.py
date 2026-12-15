import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_prenda", "ID Prenda", False),
    ("id_talla", "ID Talla", False),
]


class PrendaTallaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN PRENDA - TALLA", "RELACIÓN PRENDA - TALLA", FIELDS)
