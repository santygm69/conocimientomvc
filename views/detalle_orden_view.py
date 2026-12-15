import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_detalle", "ID Detalle", True),
    ("id_orden", "ID Orden", False),
    ("id_prenda", "ID Prenda", False),
    ("talla", "Talla", False),
    ("color", "Color", False),
    ("cantidad", "Cantidad", False),
]


class DetalleOrdenView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DETALLE DE ORDEN", "LISTA DE DETALLES DE ORDEN", FIELDS)
