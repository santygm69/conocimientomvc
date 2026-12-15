from models.assets_model import AssetModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Asset", "Nombre Archivo", "Tipo Archivo", "Categoría", "Ruta Archivo", "Tamaño (KB)", "Fecha Carga", "Descripción", "Estado"]
FIELDS = ["AssetID", "NombreArchivo", "TipoArchivo", "Categoria", "RutaArchivo", "TamanoKB", "FechaCarga", "Descripcion", "Estado"]
LABELS = {"AssetID": "ID Asset", "NombreArchivo": "Nombre Archivo", "TipoArchivo": "Tipo Archivo", "Categoria": "Categoría", "RutaArchivo": "Ruta Archivo", "TamanoKB": "Tamaño (KB)", "FechaCarga": "Fecha Carga", "Descripcion": "Descripción", "Estado": "Estado"}


class AssetController:
    def __init__(self, view):
        self.view = view
        self.model = AssetModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["AssetID"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        AssetID_val = parse_int(values.get("AssetID", ""), LABELS["AssetID"], allow_empty=not require_id)
        if require_id and AssetID_val is None:
            raise ValueError("Seleccione o ingrese un AssetID válido.")
        NombreArchivo_val = require_non_empty(values.get("NombreArchivo", ""), LABELS["NombreArchivo"])
        TipoArchivo_val = values.get("TipoArchivo", "").strip()
        Categoria_val = require_non_empty(values.get("Categoria", ""), LABELS["Categoria"])
        RutaArchivo_val = require_non_empty(values.get("RutaArchivo", ""), LABELS["RutaArchivo"])
        TamanoKB_val = (parse_float(values.get("TamanoKB", ""), LABELS["TamanoKB"], allow_empty=True) if values.get("TamanoKB", "").strip() != "" else 0.0)
        Descripcion_val = values.get("Descripcion", "").strip()
        Estado_val = (values.get("Estado", "").strip() or "ACTIVO")
        return (AssetID_val,), (NombreArchivo_val, TipoArchivo_val, Categoria_val, RutaArchivo_val, TamanoKB_val, Descripcion_val, Estado_val,), (AssetID_val, NombreArchivo_val, TipoArchivo_val, Categoria_val, RutaArchivo_val, TamanoKB_val, Descripcion_val, Estado_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en Assets.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en Assets.")

    def delete(self):
        data = self.view.get_form_data()
        AssetID_val = parse_int(data.get("AssetID", ""), LABELS["AssetID"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(AssetID_val)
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
            "Reporte de Assets",
            "ASSETS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_assets",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Assets",
            "ASSETS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_assets",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
