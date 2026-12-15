from models.patrones_model import PatronModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Patrón", "Código", "ID Prenda", "Versión", "Descripción", "Archivo Digital", "Fecha Creación", "Modificaciones", "Observaciones"]
FIELDS = ["id_patron", "codigo", "id_prenda", "version", "descripcion", "archivo_digital", "fecha_creacion", "modificaciones", "observaciones"]
LABELS = {"id_patron": "ID Patrón", "codigo": "Código", "id_prenda": "ID Prenda", "version": "Versión", "descripcion": "Descripción", "archivo_digital": "Archivo Digital", "fecha_creacion": "Fecha Creación", "modificaciones": "Modificaciones", "observaciones": "Observaciones"}


class PatronController:
    def __init__(self, view):
        self.view = view
        self.model = PatronModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_patron"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_patron_val = parse_int(values.get("id_patron", ""), LABELS["id_patron"], allow_empty=not require_id)
        if require_id and id_patron_val is None:
            raise ValueError("Seleccione o ingrese un id_patron válido.")
        codigo_val = require_non_empty(values.get("codigo", ""), LABELS["codigo"])
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        version_val = (values.get("version", "").strip() or "1.0")
        descripcion_val = values.get("descripcion", "").strip()
        archivo_digital_val = values.get("archivo_digital", "").strip()
        fecha_creacion_val = parse_date_str(values.get("fecha_creacion", ""), LABELS["fecha_creacion"], allow_empty=True)
        modificaciones_val = values.get("modificaciones", "").strip()
        observaciones_val = values.get("observaciones", "").strip()
        return (id_patron_val,), (codigo_val, id_prenda_val, version_val, descripcion_val, archivo_digital_val, fecha_creacion_val, modificaciones_val, observaciones_val,), (id_patron_val, codigo_val, id_prenda_val, version_val, descripcion_val, archivo_digital_val, fecha_creacion_val, modificaciones_val, observaciones_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en patrones.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en patrones.")

    def delete(self):
        data = self.view.get_form_data()
        id_patron_val = parse_int(data.get("id_patron", ""), LABELS["id_patron"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_patron_val)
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
            "Reporte de Patrones",
            "PATRONES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_patrones",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Patrones",
            "PATRONES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_patrones",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
