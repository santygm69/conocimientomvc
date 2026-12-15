import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("HistorialID", "ID Historial", True),
    ("ReporteID", "ID Reporte", False),
    ("FechaConsulta", "Fecha Consulta", True),
    ("Usuario", "Usuario", False),
]


class HistorialReporteView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "HISTORIAL DE CONSULTA DE REPORTES", "HISTORIAL DE REPORTES", FIELDS)
