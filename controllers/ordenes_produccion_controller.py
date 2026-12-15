from models.ordenes_produccion_model import OrdenProduccionModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Orden", "N° Orden", "Fecha", "ID Colección", "ID Taller", "Fecha Requerida", "Prioridad", "Estado"]
FIELDS = ["id_orden", "numero_orden", "fecha", "id_coleccion", "id_taller", "fecha_requerida", "prioridad", "estado"]
LABELS = {"id_orden": "ID Orden", "numero_orden": "N° Orden", "fecha": "Fecha", "id_coleccion": "ID Colección", "id_taller": "ID Taller", "fecha_requerida": "Fecha Requerida", "prioridad": "Prioridad", "estado": "Estado"}


class OrdenProduccionController:
    def __init__(self, view):
        self.view = view
        self.model = OrdenProduccionModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_orden"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_orden_val = parse_int(values.get("id_orden", ""), LABELS["id_orden"], allow_empty=not require_id)
        if require_id and id_orden_val is None:
            raise ValueError("Seleccione o ingrese un id_orden válido.")
        numero_orden_val = require_non_empty(values.get("numero_orden", ""), LABELS["numero_orden"])
        fecha_val = parse_date_str(values.get("fecha", ""), LABELS["fecha"], allow_empty=True)
        id_coleccion_val = parse_int(values.get("id_coleccion", ""), LABELS["id_coleccion"], allow_empty=True)
        id_taller_val = parse_int(values.get("id_taller", ""), LABELS["id_taller"], allow_empty=True)
        fecha_requerida_val = parse_date_str(values.get("fecha_requerida", ""), LABELS["fecha_requerida"], allow_empty=True)
        prioridad_val = (values.get("prioridad", "").strip() or "Media")
        estado_val = (values.get("estado", "").strip() or "Pendiente")
        return (id_orden_val,), (numero_orden_val, fecha_val, id_coleccion_val, id_taller_val, fecha_requerida_val, prioridad_val, estado_val,), (id_orden_val, numero_orden_val, fecha_val, id_coleccion_val, id_taller_val, fecha_requerida_val, prioridad_val, estado_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en ordenes_produccion.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en ordenes_produccion.")

    def delete(self):
        data = self.view.get_form_data()
        id_orden_val = parse_int(data.get("id_orden", ""), LABELS["id_orden"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_orden_val)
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
            "Reporte de Órdenes Prod.",
            "ORDENES_PRODUCCION",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_ordenes_produccion",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Órdenes Prod.",
            "ORDENES_PRODUCCION",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_ordenes_produccion",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
