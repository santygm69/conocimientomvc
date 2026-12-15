import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_cliente", "ID Cliente", True),
    ("documento", "Documento", False),
    ("nombre", "Nombre", False),
    ("telefono", "Teléfono", False),
    ("correo", "Correo", False),
]


class ClienteView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE CLIENTES", "LISTA DE CLIENTES", FIELDS)
