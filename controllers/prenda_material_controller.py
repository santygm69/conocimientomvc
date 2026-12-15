from models.prenda_material_model import PrendaMaterialModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Relación", "ID Prenda", "ID Material", "Cantidad"]
FIELDS = ["id_prenda_material", "id_prenda", "id_material", "cantidad"]
LABELS = {"id_prenda_material": "ID Relación", "id_prenda": "ID Prenda", "id_material": "ID Material", "cantidad": "Cantidad"}


class PrendaMaterialController:
    def __init__(self, view):
        self.view = view
        self.model = PrendaMaterialModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_prenda_material"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_prenda_material_val = parse_int(values.get("id_prenda_material", ""), LABELS["id_prenda_material"], allow_empty=not require_id)
        if require_id and id_prenda_material_val is None:
            raise ValueError("Seleccione o ingrese un id_prenda_material válido.")
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        id_material_val = parse_int(values.get("id_material", ""), LABELS["id_material"], allow_empty=False)
        cantidad_val = parse_float(values.get("cantidad", ""), LABELS["cantidad"], allow_empty=False)
        return (id_prenda_material_val,), (id_prenda_val, id_material_val, cantidad_val,), (id_prenda_material_val, id_prenda_val, id_material_val, cantidad_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en prenda_material.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en prenda_material.")

    def delete(self):
        data = self.view.get_form_data()
        id_prenda_material_val = parse_int(data.get("id_prenda_material", ""), LABELS["id_prenda_material"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_prenda_material_val)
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
            "Reporte de Prenda-Material",
            "PRENDA_MATERIAL",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_prenda_material",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Prenda-Material",
            "PRENDA_MATERIAL",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_prenda_material",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
