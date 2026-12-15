from models.reportes_model import ReporteModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Reporte", "Nombre Reporte", "Tipo Reporte", "Formato", "Fecha Generación", "Usuario Generador", "Ruta Archivo", "Observaciones"]
FIELDS = ["ReporteID", "NombreReporte", "TipoReporte", "Formato", "FechaGeneracion", "UsuarioGenerador", "RutaArchivo", "Observaciones"]
LABELS = {"ReporteID": "ID Reporte", "NombreReporte": "Nombre Reporte", "TipoReporte": "Tipo Reporte", "Formato": "Formato", "FechaGeneracion": "Fecha Generación", "UsuarioGenerador": "Usuario Generador", "RutaArchivo": "Ruta Archivo", "Observaciones": "Observaciones"}


class ReporteController:
    def __init__(self, view):
        self.view = view
        self.model = ReporteModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["ReporteID"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        ReporteID_val = parse_int(values.get("ReporteID", ""), LABELS["ReporteID"], allow_empty=not require_id)
        if require_id and ReporteID_val is None:
            raise ValueError("Seleccione o ingrese un ReporteID válido.")
        NombreReporte_val = require_non_empty(values.get("NombreReporte", ""), LABELS["NombreReporte"])
        TipoReporte_val = require_non_empty(values.get("TipoReporte", ""), LABELS["TipoReporte"])
        Formato_val = require_non_empty(values.get("Formato", ""), LABELS["Formato"])
        UsuarioGenerador_val = (values.get("UsuarioGenerador", "").strip() or "Administrador")
        RutaArchivo_val = values.get("RutaArchivo", "").strip()
        Observaciones_val = values.get("Observaciones", "").strip()
        return (ReporteID_val,), (NombreReporte_val, TipoReporte_val, Formato_val, UsuarioGenerador_val, RutaArchivo_val, Observaciones_val,), (ReporteID_val, NombreReporte_val, TipoReporte_val, Formato_val, UsuarioGenerador_val, RutaArchivo_val, Observaciones_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en Reportes.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en Reportes.")

    def delete(self):
        data = self.view.get_form_data()
        ReporteID_val = parse_int(data.get("ReporteID", ""), LABELS["ReporteID"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(ReporteID_val)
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
            "Reporte de Reportes",
            "REPORTES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_reportes",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Reportes",
            "REPORTES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_reportes",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
