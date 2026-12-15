import tkinter as tk
from tkinter import ttk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("id_despacho", "ID Despacho", True),
    ("id_cliente", "Cliente", False),
    ("id_orden", "Orden Producción", False),
    ("id_venta", "Venta Asociada", False),
    ("direccion", "Dirección", False),
    ("pais", "País", False),
    ("departamento", "Departamento", False),
    ("ciudad", "Ciudad", False),
    ("telefono", "Teléfono", False),
    ("numero_guia", "Número de Guía", False),
    ("empresa_transportadora", "Empresa Transportadora", False),
    ("observacion", "Observación", False),
    ("estado_despacho", "Estado Despacho", False),
    ("fecha_despacho", "Fecha Despacho", False),
]

DROPDOWNS = {
    "estado_despacho": ["Pendiente", "Preparando", "En tránsito", "Entregado", "Cancelado"],
    "empresa_transportadora": [
        "Servientrega",
        "Coordinadora",
        "Envía",
        "Inter rapidísimo",
        "TCC",
        "Deprisa",
        "Mensajería Propia",
    ],
}


class DespachoView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(
            parent,
            "GESTIÓN DE DESPACHOS",
            "LISTA DE DESPACHOS Y DETALLE DE ORDEN",
            FIELDS,
            DROPDOWNS,
        )
        # Permitir escribir libremente o elegir en empresa_transportadora
        if "empresa_transportadora" in self.comboboxes:
            self.comboboxes["empresa_transportadora"].configure(state="normal")

        right_panel = self.tree.master.master
        detail_box = tk.LabelFrame(
            right_panel,
            text="DETALLES DE LA ORDEN DEL DESPACHO SELECCIONADO",
            bg="white",
            fg="#1B365D",
            font=("Segoe UI", 8, "bold"),
            padx=6,
            pady=4,
        )
        detail_box.pack(fill="x", padx=6, pady=(0, 6))

        d_cols = ("id_detalle", "codigo", "prenda", "talla", "color", "cantidad")
        self.order_detail_tree = ttk.Treeview(detail_box, columns=d_cols, show="headings", height=4)
        for cid, txt, w in [
            ("id_detalle", "ID Det.", 65),
            ("codigo", "Código", 90),
            ("prenda", "Prenda", 210),
            ("talla", "Talla", 70),
            ("color", "Color", 95),
            ("cantidad", "Cantidad", 80),
        ]:
            self.order_detail_tree.heading(cid, text=txt)
            self.order_detail_tree.column(cid, width=w, anchor="w")
        self.order_detail_tree.pack(fill="x")

        if "id_orden" in self.comboboxes:
            self.comboboxes["id_orden"].bind("<<ComboboxSelected>>", lambda _e: self._run("load_selected_order_details"))

    def _on_row_select(self, event):
        super()._on_row_select(event)
        self._run("load_selected_order_details")

    def populate_order_details(self, rows: list):
        for item in self.order_detail_tree.get_children():
            self.order_detail_tree.delete(item)
        for r in rows:
            self.order_detail_tree.insert("", tk.END, values=r)
