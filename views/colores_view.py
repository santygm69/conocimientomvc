import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_color", "ID Color", True),
    ("nombre_color", "Nombre Color", False),
]


class ColorView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE COLORES", "LISTA DE COLORES", FIELDS)
