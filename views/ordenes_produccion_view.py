import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_orden", "ID Orden", True),
    ("numero_orden", "N° Orden", False),
    ("fecha", "Fecha", False),
    ("id_coleccion", "ID Colección", False),
    ("id_taller", "ID Taller", False),
    ("fecha_requerida", "Fecha Requerida", False),
    ("prioridad", "Prioridad", False),
    ("estado", "Estado", False),
]


class OrdenProduccionView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN ÓRDENES DE PRODUCCIÓN", "LISTA DE ÓRDENES DE PRODUCCIÓN", FIELDS)
