import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("AssetPrendaID", "ID Asset-Prenda", True),
    ("AssetID", "ID Asset", False),
    ("PrendaID", "ID Prenda", False),
]


class AssetsPrendaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN ASSETS - PRENDA", "RELACIÓN ASSETS - PRENDA", FIELDS)
