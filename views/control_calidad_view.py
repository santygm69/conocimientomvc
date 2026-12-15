import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_control", "ID Control", True),
    ("codigo_inspeccion", "Código Inspección", False),
    ("id_orden", "ID Orden", False),
    ("fecha", "Fecha", False),
    ("inspector", "Inspector", False),
    ("aspectos_evaluados", "Aspectos Evaluados", False),
    ("defectos", "Defectos", False),
    ("porcentaje_rechazo", "% Rechazo", False),
    ("decision_final", "Decisión Final", False),
]


class ControlCalidadView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN CONTROL DE CALIDAD", "LISTA DE INSPECCIONES DE CALIDAD", FIELDS)
