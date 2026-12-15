from models.clientes_model import ClienteModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Cliente", "Documento", "Nombre", "Teléfono", "Correo"]
FIELDS = ["id_cliente", "documento", "nombre", "telefono", "correo"]
LABELS = {"id_cliente": "ID Cliente", "documento": "Documento", "nombre": "Nombre", "telefono": "Teléfono", "correo": "Correo"}


class ClienteController:
    def __init__(self, view):
        self.view = view
        self.model = ClienteModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_cliente"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_cliente_val = parse_int(values.get("id_cliente", ""), LABELS["id_cliente"], allow_empty=not require_id)
        if require_id and id_cliente_val is None:
            raise ValueError("Seleccione o ingrese un id_cliente válido.")
        documento_val = require_non_empty(values.get("documento", ""), LABELS["documento"])
        nombre_val = require_non_empty(values.get("nombre", ""), LABELS["nombre"])
        telefono_val = values.get("telefono", "").strip()
        correo_val = values.get("correo", "").strip()
        return (id_cliente_val,), (documento_val, nombre_val, telefono_val, correo_val,), (id_cliente_val, documento_val, nombre_val, telefono_val, correo_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en clientes.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en clientes.")

    def delete(self):
        data = self.view.get_form_data()
        id_cliente_val = parse_int(data.get("id_cliente", ""), LABELS["id_cliente"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_cliente_val)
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
            "Reporte de Clientes",
            "CLIENTES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_clientes",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Clientes",
            "CLIENTES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_clientes",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
