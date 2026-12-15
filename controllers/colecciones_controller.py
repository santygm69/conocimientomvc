from models.colecciones_model import ColeccionModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Colección", "Nombre", "Temporada", "Año", "Concepto Creativo", "Segmento Objetivo", "Fecha Lanzamiento", "Responsable Creativo", "Estado", "ID Diseñador"]
FIELDS = ["id_coleccion", "nombre", "temporada", "anio", "concepto_creativo", "segmento_objetivo", "fecha_lanzamiento", "responsable_creativo", "estado", "id_disenador"]
LABELS = {"id_coleccion": "ID Colección", "nombre": "Nombre", "temporada": "Temporada", "anio": "Año", "concepto_creativo": "Concepto Creativo", "segmento_objetivo": "Segmento Objetivo", "fecha_lanzamiento": "Fecha Lanzamiento", "responsable_creativo": "Responsable Creativo", "estado": "Estado", "id_disenador": "ID Diseñador"}


class ColeccionController:
    def __init__(self, view):
        self.view = view
        self.model = ColeccionModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_coleccion"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_coleccion_val = parse_int(values.get("id_coleccion", ""), LABELS["id_coleccion"], allow_empty=not require_id)
        if require_id and id_coleccion_val is None:
            raise ValueError("Seleccione o ingrese un id_coleccion válido.")
        nombre_val = require_non_empty(values.get("nombre", ""), LABELS["nombre"])
        temporada_val = values.get("temporada", "").strip()
        anio_val = (parse_int(values.get("anio", ""), LABELS["anio"], allow_empty=True) if values.get("anio", "").strip() != "" else 2026)
        concepto_creativo_val = values.get("concepto_creativo", "").strip()
        segmento_objetivo_val = values.get("segmento_objetivo", "").strip()
        fecha_lanzamiento_val = parse_date_str(values.get("fecha_lanzamiento", ""), LABELS["fecha_lanzamiento"], allow_empty=True)
        responsable_creativo_val = values.get("responsable_creativo", "").strip()
        estado_val = (values.get("estado", "").strip() or "Activa")
        id_disenador_val = parse_int(values.get("id_disenador", ""), LABELS["id_disenador"], allow_empty=True)
        return (id_coleccion_val,), (nombre_val, temporada_val, anio_val, concepto_creativo_val, segmento_objetivo_val, fecha_lanzamiento_val, responsable_creativo_val, estado_val, id_disenador_val,), (id_coleccion_val, nombre_val, temporada_val, anio_val, concepto_creativo_val, segmento_objetivo_val, fecha_lanzamiento_val, responsable_creativo_val, estado_val, id_disenador_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en colecciones.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en colecciones.")

    def delete(self):
        data = self.view.get_form_data()
        id_coleccion_val = parse_int(data.get("id_coleccion", ""), LABELS["id_coleccion"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_coleccion_val)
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
            "Reporte de Colecciones",
            "COLECCIONES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_colecciones",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Colecciones",
            "COLECCIONES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_colecciones",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
