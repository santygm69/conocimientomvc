import tkinter as tk
from views.base_crud_view import BaseCrudView

FIELDS = [
    ("FacturaID", "ID Factura", True),
    ("NumeroFactura", "N° Factura", False),
    ("FechaFactura", "Fecha Factura", False),
    ("ClienteID", "ID Cliente", False),
    ("OrdenID", "ID Orden", False),
    ("Subtotal", "Subtotal", False),
    ("IVA", "IVA", False),
    ("Total", "Total", False),
    ("MetodoPago", "Método Pago", False),
    ("EstadoFactura", "Estado Factura", False),
    ("Observaciones", "Observaciones", False),
]


class FacturaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN Y FACTURACIÓN", "LISTA DE FACTURAS", FIELDS)

        tk.Button(
            self.btn_row2,
            text="Ver Factura PDF",
            bg="#0DCAF0",
            fg="black",
            font=("Segoe UI", 8, "bold"),
            relief="flat",
            padx=6,
            pady=5,
            command=lambda: self._run("print_selected_invoice", send_to_printer=False),
        ).pack(side="left", padx=2, expand=True, fill="x")

        tk.Button(
            self.btn_row2,
            text="Imprimir",
            bg="#212529",
            fg="white",
            font=("Segoe UI", 8, "bold"),
            relief="flat",
            padx=6,
            pady=5,
            command=lambda: self._run("print_selected_invoice", send_to_printer=True),
        ).pack(side="left", padx=2, expand=True, fill="x")
