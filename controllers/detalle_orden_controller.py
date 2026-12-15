from models.detalle_orden_model import DetalleOrdenModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Detalle", "ID Orden", "ID Prenda", "Talla", "Color", "Cantidad"]
FIELDS = ["id_detalle", "id_orden", "id_prenda", "talla", "color", "cantidad"]
LABELS = {"id_detalle": "ID Detalle", "id_orden": "ID Orden", "id_prenda": "ID Prenda", "talla": "Talla", "color": "Color", "cantidad": "Cantidad"}


class DetalleOrdenController:
    def __init__(self, view):
        self.view = view
        self.model = DetalleOrdenModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_detalle"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_detalle_val = parse_int(values.get("id_detalle", ""), LABELS["id_detalle"], allow_empty=not require_id)
        if require_id and id_detalle_val is None:
            raise ValueError("Seleccione o ingrese un id_detalle válido.")
        id_orden_val = parse_int(values.get("id_orden", ""), LABELS["id_orden"], allow_empty=False)
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        talla_val = values.get("talla", "").strip()
        color_val = values.get("color", "").strip()
        cantidad_val = parse_int(values.get("cantidad", ""), LABELS["cantidad"], allow_empty=False)
        return (id_detalle_val,), (id_orden_val, id_prenda_val, talla_val, color_val, cantidad_val,), (id_detalle_val, id_orden_val, id_prenda_val, talla_val, color_val, cantidad_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en detalle_orden.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en detalle_orden.")

    def delete(self):
        data = self.view.get_form_data()
        id_detalle_val = parse_int(data.get("id_detalle", ""), LABELS["id_detalle"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_detalle_val)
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
            "Reporte de Detalle Orden",
            "DETALLE_ORDEN",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_detalle_orden",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Detalle Orden",
            "DETALLE_ORDEN",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_detalle_orden",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
