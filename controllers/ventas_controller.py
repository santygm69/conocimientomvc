from models.ventas_model import VentaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Venta", "N° Transacción", "Fecha Hora (YYYY-MM-DD HH:MM:SS)", "ID Tienda", "ID Cliente", "Vendedor", "Forma Pago", "Total", "Comprobante"]
FIELDS = ["id_venta", "numero_transaccion", "fecha_hora", "id_tienda", "id_cliente", "vendedor", "forma_pago", "total", "comprobante"]
LABELS = {"id_venta": "ID Venta", "numero_transaccion": "N° Transacción", "fecha_hora": "Fecha Hora (YYYY-MM-DD HH:MM:SS)", "id_tienda": "ID Tienda", "id_cliente": "ID Cliente", "vendedor": "Vendedor", "forma_pago": "Forma Pago", "total": "Total", "comprobante": "Comprobante"}


class VentaController:
    def __init__(self, view):
        self.view = view
        self.model = VentaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_venta"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_venta_val = parse_int(values.get("id_venta", ""), LABELS["id_venta"], allow_empty=not require_id)
        if require_id and id_venta_val is None:
            raise ValueError("Seleccione o ingrese un id_venta válido.")
        numero_transaccion_val = require_non_empty(values.get("numero_transaccion", ""), LABELS["numero_transaccion"])
        fecha_hora_val = parse_datetime_str(values.get("fecha_hora", ""), LABELS["fecha_hora"], allow_empty=True)
        id_tienda_val = parse_int(values.get("id_tienda", ""), LABELS["id_tienda"], allow_empty=False)
        id_cliente_val = parse_int(values.get("id_cliente", ""), LABELS["id_cliente"], allow_empty=True)
        vendedor_val = values.get("vendedor", "").strip()
        forma_pago_val = (values.get("forma_pago", "").strip() or "Efectivo")
        total_val = (parse_float(values.get("total", ""), LABELS["total"], allow_empty=True) if values.get("total", "").strip() != "" else 0.0)
        comprobante_val = (values.get("comprobante", "").strip() or "Factura")
        return (id_venta_val,), (numero_transaccion_val, fecha_hora_val, id_tienda_val, id_cliente_val, vendedor_val, forma_pago_val, total_val, comprobante_val,), (id_venta_val, numero_transaccion_val, fecha_hora_val, id_tienda_val, id_cliente_val, vendedor_val, forma_pago_val, total_val, comprobante_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en ventas.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en ventas.")

    def delete(self):
        data = self.view.get_form_data()
        id_venta_val = parse_int(data.get("id_venta", ""), LABELS["id_venta"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_venta_val)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro eliminado correctamente.")

    def search(self):
        term = self.view.get_search_term().strip().lower()
        rows = self.model.get_all()
        filtered = [
            [r.get(f) for f in FIELDS]
            for r in rows
            if not term or any(term in str(r.get(f) or "").lower() for f in FIELDS)
        ]
        self.view.populate_table(filtered)

    def export_excel(self):
        path = export_to_excel(
            "Reporte de Ventas",
            "VENTAS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_ventas",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Ventas",
            "VENTAS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_ventas",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
