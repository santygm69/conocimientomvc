from models.disenadores_model import DisenadorModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Diseñador", "Nombres", "Apellidos", "Especialidad", "Formación Académica", "Años Exp.", "Estilo Característico", "Reconocimientos"]
FIELDS = ["id_disenador", "nombres", "apellidos", "especialidad", "formacion_academica", "anios_experiencia", "estilo_caracteristico", "reconocimientos"]
LABELS = {"id_disenador": "ID Diseñador", "nombres": "Nombres", "apellidos": "Apellidos", "especialidad": "Especialidad", "formacion_academica": "Formación Académica", "anios_experiencia": "Años Exp.", "estilo_caracteristico": "Estilo Característico", "reconocimientos": "Reconocimientos"}


class DisenadorController:
    def __init__(self, view):
        self.view = view
        self.model = DisenadorModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_disenador"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_disenador_val = parse_int(values.get("id_disenador", ""), LABELS["id_disenador"], allow_empty=not require_id)
        if require_id and id_disenador_val is None:
            raise ValueError("Seleccione o ingrese un id_disenador válido.")
        nombres_val = require_non_empty(values.get("nombres", ""), LABELS["nombres"])
        apellidos_val = require_non_empty(values.get("apellidos", ""), LABELS["apellidos"])
        especialidad_val = values.get("especialidad", "").strip()
        formacion_academica_val = values.get("formacion_academica", "").strip()
        anios_experiencia_val = (parse_int(values.get("anios_experiencia", ""), LABELS["anios_experiencia"], allow_empty=True) if values.get("anios_experiencia", "").strip() != "" else 0)
        estilo_caracteristico_val = values.get("estilo_caracteristico", "").strip()
        reconocimientos_val = values.get("reconocimientos", "").strip()
        return (id_disenador_val,), (nombres_val, apellidos_val, especialidad_val, formacion_academica_val, anios_experiencia_val, estilo_caracteristico_val, reconocimientos_val,), (id_disenador_val, nombres_val, apellidos_val, especialidad_val, formacion_academica_val, anios_experiencia_val, estilo_caracteristico_val, reconocimientos_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en disenadores.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en disenadores.")

    def delete(self):
        data = self.view.get_form_data()
        id_disenador_val = parse_int(data.get("id_disenador", ""), LABELS["id_disenador"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_disenador_val)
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
            "Reporte de Diseñadores",
            "DISENADORES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_disenadores",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Diseñadores",
            "DISENADORES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_disenadores",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
