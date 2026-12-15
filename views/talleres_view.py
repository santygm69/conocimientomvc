import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_taller", "ID Taller", True),
    ("codigo", "Código", False),
    ("nombre", "Nombre", False),
    ("direccion", "Dirección", False),
    ("telefono", "Teléfono", False),
    ("correo", "Correo", False),
    ("contacto_principal", "Contacto Principal", False),
    ("especialidad", "Especialidad", False),
    ("capacidad_produccion", "Capacidad Prod.", False),
    ("calidad_habitual", "Calidad Habitual", False),
    ("condiciones_contractuales", "Cond. Contractuales", False),
]


class TallerView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE TALLERES", "LISTA DE TALLERES", FIELDS)
