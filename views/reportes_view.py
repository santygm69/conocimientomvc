import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("ReporteID", "ID Reporte", True),
    ("NombreReporte", "Nombre Reporte", False),
    ("TipoReporte", "Tipo Reporte", False),
    ("Formato", "Formato", False),
    ("FechaGeneracion", "Fecha Generación", True),
    ("UsuarioGenerador", "Usuario Generador", False),
    ("RutaArchivo", "Ruta Archivo", False),
    ("Observaciones", "Observaciones", False),
]


class ReporteView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE REPORTES", "REGISTRO DE REPORTES GENERADOS", FIELDS, {"TipoReporte": ["CLIENTES", "DISENADORES", "COLECCIONES", "PRENDAS", "MATERIALES", "ORDENES", "FACTURAS"], "Formato": ["PDF", "EXCEL"]})
