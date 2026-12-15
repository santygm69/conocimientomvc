import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("AuditoriaID", "ID Auditoría", True),
    ("MaterialID", "ID Material", False),
    ("Accion", "Acción", False),
    ("ValorAnterior", "Valor Anterior", False),
    ("ValorNuevo", "Valor Nuevo", False),
    ("Usuario", "Usuario", False),
    ("FechaHora", "Fecha Hora", False),
]


class MaterialesAuditoriaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "AUDITORÍA DE MATERIALES", "HISTORIAL DE AUDITORÍA DE MATERIALES", FIELDS)
