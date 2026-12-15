from models.assetsprenda_model import AssetsPrendaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Asset-Prenda", "ID Asset", "ID Prenda"]
FIELDS = ["AssetPrendaID", "AssetID", "PrendaID"]
LABELS = {"AssetPrendaID": "ID Asset-Prenda", "AssetID": "ID Asset", "PrendaID": "ID Prenda"}


class AssetsPrendaController:
    def __init__(self, view):
        self.view = view
        self.model = AssetsPrendaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["AssetPrendaID"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        AssetPrendaID_val = parse_int(values.get("AssetPrendaID", ""), LABELS["AssetPrendaID"], allow_empty=not require_id)
        if require_id and AssetPrendaID_val is None:
            raise ValueError("Seleccione o ingrese un AssetPrendaID válido.")
        AssetID_val = parse_int(values.get("AssetID", ""), LABELS["AssetID"], allow_empty=False)
        PrendaID_val = parse_int(values.get("PrendaID", ""), LABELS["PrendaID"], allow_empty=False)
        return (AssetPrendaID_val,), (AssetID_val, PrendaID_val,), (AssetPrendaID_val, AssetID_val, PrendaID_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en AssetsPrenda.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en AssetsPrenda.")

    def delete(self):
        data = self.view.get_form_data()
        AssetPrendaID_val = parse_int(data.get("AssetPrendaID", ""), LABELS["AssetPrendaID"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(AssetPrendaID_val)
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
            "Reporte de Assets-Prenda",
            "ASSETSPRENDA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_assetsprenda",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Assets-Prenda",
            "ASSETSPRENDA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_assetsprenda",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
