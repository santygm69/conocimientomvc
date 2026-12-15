from models.talleres_model import TallerModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Taller", "Código", "Nombre", "Dirección", "Teléfono", "Correo", "Contacto Principal", "Especialidad", "Capacidad Prod.", "Calidad Habitual", "Cond. Contractuales"]
FIELDS = ["id_taller", "codigo", "nombre", "direccion", "telefono", "correo", "contacto_principal", "especialidad", "capacidad_produccion", "calidad_habitual", "condiciones_contractuales"]
LABELS = {"id_taller": "ID Taller", "codigo": "Código", "nombre": "Nombre", "direccion": "Dirección", "telefono": "Teléfono", "correo": "Correo", "contacto_principal": "Contacto Principal", "especialidad": "Especialidad", "capacidad_produccion": "Capacidad Prod.", "calidad_habitual": "Calidad Habitual", "condiciones_contractuales": "Cond. Contractuales"}


class TallerController:
    def __init__(self, view):
        self.view = view
        self.model = TallerModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_taller"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_taller_val = parse_int(values.get("id_taller", ""), LABELS["id_taller"], allow_empty=not require_id)
        if require_id and id_taller_val is None:
            raise ValueError("Seleccione o ingrese un id_taller válido.")
        codigo_val = require_non_empty(values.get("codigo", ""), LABELS["codigo"])
        nombre_val = require_non_empty(values.get("nombre", ""), LABELS["nombre"])
        direccion_val = values.get("direccion", "").strip()
        telefono_val = values.get("telefono", "").strip()
        correo_val = values.get("correo", "").strip()
        contacto_principal_val = values.get("contacto_principal", "").strip()
        especialidad_val = values.get("especialidad", "").strip()
        capacidad_produccion_val = (parse_int(values.get("capacidad_produccion", ""), LABELS["capacidad_produccion"], allow_empty=True) if values.get("capacidad_produccion", "").strip() != "" else 0)
        calidad_habitual_val = values.get("calidad_habitual", "").strip()
        condiciones_contractuales_val = values.get("condiciones_contractuales", "").strip()
        return (id_taller_val,), (codigo_val, nombre_val, direccion_val, telefono_val, correo_val, contacto_principal_val, especialidad_val, capacidad_produccion_val, calidad_habitual_val, condiciones_contractuales_val,), (id_taller_val, codigo_val, nombre_val, direccion_val, telefono_val, correo_val, contacto_principal_val, especialidad_val, capacidad_produccion_val, calidad_habitual_val, condiciones_contractuales_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en talleres.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en talleres.")

    def delete(self):
        data = self.view.get_form_data()
        id_taller_val = parse_int(data.get("id_taller", ""), LABELS["id_taller"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_taller_val)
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
            "Reporte de Talleres",
            "TALLERES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_talleres",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Talleres",
            "TALLERES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_talleres",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
