from models.materialesauditoria_model import MaterialesAuditoriaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Auditoría", "ID Material", "Acción", "Valor Anterior", "Valor Nuevo", "Usuario", "Fecha Hora"]
FIELDS = ["AuditoriaID", "MaterialID", "Accion", "ValorAnterior", "ValorNuevo", "Usuario", "FechaHora"]
LABELS = {"AuditoriaID": "ID Auditoría", "MaterialID": "ID Material", "Accion": "Acción", "ValorAnterior": "Valor Anterior", "ValorNuevo": "Valor Nuevo", "Usuario": "Usuario", "FechaHora": "Fecha Hora"}


class MaterialesAuditoriaController:
    def __init__(self, view):
        self.view = view
        self.model = MaterialesAuditoriaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["AuditoriaID"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        AuditoriaID_val = parse_int(values.get("AuditoriaID", ""), LABELS["AuditoriaID"], allow_empty=not require_id)
        if require_id and AuditoriaID_val is None:
            raise ValueError("Seleccione o ingrese un AuditoriaID válido.")
        MaterialID_val = parse_int(values.get("MaterialID", ""), LABELS["MaterialID"], allow_empty=False)
        Accion_val = require_non_empty(values.get("Accion", ""), LABELS["Accion"])
        ValorAnterior_val = values.get("ValorAnterior", "").strip()
        ValorNuevo_val = values.get("ValorNuevo", "").strip()
        Usuario_val = values.get("Usuario", "").strip()
        FechaHora_val = parse_datetime_str(values.get("FechaHora", ""), LABELS["FechaHora"], allow_empty=True)
        return (AuditoriaID_val,), (MaterialID_val, Accion_val, ValorAnterior_val, ValorNuevo_val, Usuario_val, FechaHora_val,), (AuditoriaID_val, MaterialID_val, Accion_val, ValorAnterior_val, ValorNuevo_val, Usuario_val, FechaHora_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en MaterialesAuditoria.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en MaterialesAuditoria.")

    def delete(self):
        data = self.view.get_form_data()
        AuditoriaID_val = parse_int(data.get("AuditoriaID", ""), LABELS["AuditoriaID"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(AuditoriaID_val)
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
            "Reporte de Auditoría Mat.",
            "MATERIALESAUDITORIA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_materialesauditoria",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Auditoría Mat.",
            "MATERIALESAUDITORIA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_materialesauditoria",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
