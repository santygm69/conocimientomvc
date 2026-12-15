from models.control_calidad_model import ControlCalidadModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Control", "Código Inspección", "ID Orden", "Fecha", "Inspector", "Aspectos Evaluados", "Defectos", "% Rechazo", "Decisión Final"]
FIELDS = ["id_control", "codigo_inspeccion", "id_orden", "fecha", "inspector", "aspectos_evaluados", "defectos", "porcentaje_rechazo", "decision_final"]
LABELS = {"id_control": "ID Control", "codigo_inspeccion": "Código Inspección", "id_orden": "ID Orden", "fecha": "Fecha", "inspector": "Inspector", "aspectos_evaluados": "Aspectos Evaluados", "defectos": "Defectos", "porcentaje_rechazo": "% Rechazo", "decision_final": "Decisión Final"}


class ControlCalidadController:
    def __init__(self, view):
        self.view = view
        self.model = ControlCalidadModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_control"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_control_val = parse_int(values.get("id_control", ""), LABELS["id_control"], allow_empty=not require_id)
        if require_id and id_control_val is None:
            raise ValueError("Seleccione o ingrese un id_control válido.")
        codigo_inspeccion_val = require_non_empty(values.get("codigo_inspeccion", ""), LABELS["codigo_inspeccion"])
        id_orden_val = parse_int(values.get("id_orden", ""), LABELS["id_orden"], allow_empty=False)
        fecha_val = parse_date_str(values.get("fecha", ""), LABELS["fecha"], allow_empty=True)
        inspector_val = values.get("inspector", "").strip()
        aspectos_evaluados_val = values.get("aspectos_evaluados", "").strip()
        defectos_val = values.get("defectos", "").strip()
        porcentaje_rechazo_val = (parse_float(values.get("porcentaje_rechazo", ""), LABELS["porcentaje_rechazo"], allow_empty=True) if values.get("porcentaje_rechazo", "").strip() != "" else 0.0)
        decision_final_val = (values.get("decision_final", "").strip() or "Aprobado")
        return (id_control_val,), (codigo_inspeccion_val, id_orden_val, fecha_val, inspector_val, aspectos_evaluados_val, defectos_val, porcentaje_rechazo_val, decision_final_val,), (id_control_val, codigo_inspeccion_val, id_orden_val, fecha_val, inspector_val, aspectos_evaluados_val, defectos_val, porcentaje_rechazo_val, decision_final_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en control_calidad.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en control_calidad.")

    def delete(self):
        data = self.view.get_form_data()
        id_control_val = parse_int(data.get("id_control", ""), LABELS["id_control"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_control_val)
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
            "Reporte de Control Calidad",
            "CONTROL_CALIDAD",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_control_calidad",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Control Calidad",
            "CONTROL_CALIDAD",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_control_calidad",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
