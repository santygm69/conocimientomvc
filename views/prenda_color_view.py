import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_prenda", "ID Prenda", False),
    ("id_color", "ID Color", False),
]


class PrendaColorView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN PRENDA - COLOR", "RELACIÓN PRENDA - COLOR", FIELDS)
