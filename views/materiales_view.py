import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_material", "ID Material", True),
    ("codigo", "Código", False),
    ("tipo", "Tipo", False),
    ("nombre", "Nombre", False),
    ("descripcion", "Descripción", False),
    ("composicion", "Composición", False),
    ("origen", "Origen", False),
    ("proveedor", "Proveedor", False),
    ("unidad_medida", "Unidad Medida", False),
    ("precio_unitario", "Precio Unitario", False),
    ("tiempo_abastecimiento", "Tiempo Abast. (días)", False),
    ("stock_minimo", "Stock Mínimo", False),
]


class MaterialView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE MATERIALES", "LISTA DE MATERIALES", FIELDS)
