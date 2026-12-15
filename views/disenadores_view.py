import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_disenador", "ID Diseñador", True),
    ("nombres", "Nombres", False),
    ("apellidos", "Apellidos", False),
    ("especialidad", "Especialidad", False),
    ("formacion_academica", "Formación Académica", False),
    ("anios_experiencia", "Años Exp.", False),
    ("estilo_caracteristico", "Estilo Característico", False),
    ("reconocimientos", "Reconocimientos", False),
]


class DisenadorView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE DISEÑADORES", "LISTA DE DISEÑADORES", FIELDS)
