from models.detalle_venta_model import DetalleVentaModel
from utils.validators import (
    parse_int,
    parse_float,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = [
    "ID Detalle Venta", "ID Venta", "ID Prenda", "ID Talla", "ID Color",
    "Cantidad", "Precio Unitario", "Descuento", "Estado"
]
FIELDS = [
    "id_detalle_venta", "id_venta", "id_prenda", "id_talla", "id_color",
    "cantidad", "precio_unitario", "descuento", "estado"
]
LABELS = {
    "id_detalle_venta": "ID Detalle Venta",
    "id_venta": "ID Venta",
    "id_prenda": "ID Prenda",
    "id_talla": "ID Talla",
    "id_color": "ID Color",
    "cantidad": "Cantidad",
    "precio_unitario": "Precio Unitario",
    "descuento": "Descuento",
    "estado": "Estado",
}


class DetalleVentaController:
    def __init__(self, view):
        self.view = view
        self.model = DetalleVentaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_detalle_venta"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_detalle_venta_val = parse_int(values.get("id_detalle_venta", ""), LABELS["id_detalle_venta"], allow_empty=not require_id)
        if require_id and id_detalle_venta_val is None:
            raise ValueError("Seleccione o ingrese un id_detalle_venta válido.")
        id_venta_val = parse_int(values.get("id_venta", ""), LABELS["id_venta"], allow_empty=False)
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        id_talla_val = parse_int(values.get("id_talla", ""), LABELS["id_talla"], allow_empty=False)
        id_color_val = parse_int(values.get("id_color", ""), LABELS["id_color"], allow_empty=False)
        cantidad_val = parse_int(values.get("cantidad", ""), LABELS["cantidad"], allow_empty=False)
        precio_unitario_val = parse_float(values.get("precio_unitario", ""), LABELS["precio_unitario"], allow_empty=False)
        descuento_val = (
            parse_float(values.get("descuento", ""), LABELS["descuento"], allow_empty=True)
            if values.get("descuento", "").strip() != ""
            else 0.0
        )
        estado_val = values.get("estado", "").strip() or "pendiente de pago"
        if estado_val not in ("pendiente de pago", "pagado"):
            raise ValueError("El estado debe ser 'pendiente de pago' o 'pagado'.")
        return (
            (id_detalle_venta_val,),
            (id_venta_val, id_prenda_val, id_talla_val, id_color_val, cantidad_val, precio_unitario_val, descuento_val, estado_val),
            (id_detalle_venta_val, id_venta_val, id_prenda_val, id_talla_val, id_color_val, cantidad_val, precio_unitario_val, descuento_val, estado_val),
        )

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en detalle_venta.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en detalle_venta.")

    def delete(self):
        data = self.view.get_form_data()
        id_detalle_venta_val = parse_int(data.get("id_detalle_venta", ""), LABELS["id_detalle_venta"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_detalle_venta_val)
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
        path = export_to_excel("Reporte de Detalle Venta", "DETALLE_VENTA", HEADERS, self.view.get_table_rows(), "reporte_detalle_venta")
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf("Reporte de Detalle Venta", "DETALLE_VENTA", HEADERS, self.view.get_table_rows(), "reporte_detalle_venta")
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
