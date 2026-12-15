import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_tienda", "ID Tienda", True),
    ("codigo", "Código", False),
    ("nombre", "Nombre", False),
    ("ubicacion", "Ubicación", False),
    ("tamanio", "Tamaño (m2)", False),
    ("fecha_apertura", "Fecha Apertura (YYYY-MM-DD)", False),
    ("horario", "Horario", False),
    ("responsable", "Responsable", False),
    ("numero_empleados", "N° Empleados", False),
    ("ventas_promedio", "Ventas Promedio", False),
    ("capacidad_almacenamiento", "Cap. Almacenamiento", False),
]


class TiendaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE TIENDAS", "LISTA DE TIENDAS", FIELDS)
