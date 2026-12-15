import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_detalle_venta", "ID Detalle Venta", True),
    ("id_venta", "ID Venta", False),
    ("id_prenda", "ID Prenda", False),
    ("id_talla", "ID Talla", False),
    ("id_color", "ID Color", False),
    ("cantidad", "Cantidad", False),
    ("precio_unitario", "Precio Unitario", False),
    ("descuento", "Descuento", False),
    ("estado", "Estado", False),
]

DROPDOWNS = {
    "estado": ["pendiente de pago", "pagado"],
}


class DetalleVentaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DETALLE DE VENTA", "LISTA DE DETALLES DE VENTA", FIELDS, DROPDOWNS)
