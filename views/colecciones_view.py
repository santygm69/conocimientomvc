import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_coleccion", "ID Colección", True),
    ("nombre", "Nombre", False),
    ("temporada", "Temporada", False),
    ("anio", "Año", False),
    ("concepto_creativo", "Concepto Creativo", False),
    ("segmento_objetivo", "Segmento Objetivo", False),
    ("fecha_lanzamiento", "Fecha Lanzamiento", False),
    ("responsable_creativo", "Responsable Creativo", False),
    ("estado", "Estado", False),
    ("id_disenador", "ID Diseñador", False),
]


class ColeccionView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE COLECCIONES", "LISTA DE COLECCIONES", FIELDS)
