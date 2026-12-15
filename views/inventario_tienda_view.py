import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_inventario", "ID Inventario", True),
    ("id_tienda", "ID Tienda", False),
    ("id_prenda", "ID Prenda", False),
    ("id_talla", "ID Talla", False),
    ("id_color", "ID Color", False),
    ("cantidad", "Cantidad", False),
    ("ubicacion_tienda", "Ubicación Tienda", False),
    ("precio_actual", "Precio Actual", False),
    ("fecha_reposicion", "Fecha Reposición", False),
]


class InventarioTiendaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN INVENTARIO TIENDA", "INVENTARIO POR TIENDA", FIELDS)
