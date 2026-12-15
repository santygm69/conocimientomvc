import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_talla", "ID Talla", True),
    ("nombre_talla", "Nombre Talla", False),
]


class TallaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE TALLAS", "LISTA DE TALLAS", FIELDS)
