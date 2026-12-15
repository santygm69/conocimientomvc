import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_venta", "ID Venta", True),
    ("numero_transaccion", "N° Transacción", False),
    ("fecha_hora", "Fecha Hora (YYYY-MM-DD HH:MM:SS)", False),
    ("id_tienda", "ID Tienda", False),
    ("id_cliente", "ID Cliente", False),
    ("vendedor", "Vendedor", False),
    ("forma_pago", "Forma Pago", False),
    ("total", "Total", False),
    ("comprobante", "Comprobante", False),
]


class VentaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE VENTAS", "LISTA DE VENTAS", FIELDS)
