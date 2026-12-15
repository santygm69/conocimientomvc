from models.prenda_talla_model import PrendaTallaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Prenda", "ID Talla"]
FIELDS = ["id_prenda", "id_talla"]
LABELS = {"id_prenda": "ID Prenda", "id_talla": "ID Talla"}


class PrendaTallaController:
    def __init__(self, view):
        self.view = view
        self.model = PrendaTallaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {f"{r['id_prenda']}_{r['id_talla']}": r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=not require_id)
        if require_id and id_prenda_val is None:
            raise ValueError("Seleccione o ingrese un id_prenda válido.")
        id_talla_val = parse_int(values.get("id_talla", ""), LABELS["id_talla"], allow_empty=not require_id)
        if require_id and id_talla_val is None:
            raise ValueError("Seleccione o ingrese un id_talla válido.")
        if id_prenda_val is None:
            raise ValueError("El campo '" + LABELS["id_prenda"] + "' es obligatorio.")
        if id_talla_val is None:
            raise ValueError("El campo '" + LABELS["id_talla"] + "' es obligatorio.")
        return (id_prenda_val, id_talla_val,), (id_prenda_val, id_talla_val,), (id_prenda_val, id_talla_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en prenda_talla.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en prenda_talla.")

    def delete(self):
        data = self.view.get_form_data()
        id_prenda_val = parse_int(data.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        id_talla_val = parse_int(data.get("id_talla", ""), LABELS["id_talla"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_prenda_val, id_talla_val)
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
            "Reporte de Prenda-Talla",
            "PRENDA_TALLA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_prenda_talla",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Prenda-Talla",
            "PRENDA_TALLA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_prenda_talla",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
