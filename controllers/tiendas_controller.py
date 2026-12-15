from models.tiendas_model import TiendaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Tienda", "Código", "Nombre", "Ubicación", "Tamaño (m2)", "Fecha Apertura (YYYY-MM-DD)", "Horario", "Responsable", "N° Empleados", "Ventas Promedio", "Cap. Almacenamiento"]
FIELDS = ["id_tienda", "codigo", "nombre", "ubicacion", "tamanio", "fecha_apertura", "horario", "responsable", "numero_empleados", "ventas_promedio", "capacidad_almacenamiento"]
LABELS = {"id_tienda": "ID Tienda", "codigo": "Código", "nombre": "Nombre", "ubicacion": "Ubicación", "tamanio": "Tamaño (m2)", "fecha_apertura": "Fecha Apertura (YYYY-MM-DD)", "horario": "Horario", "responsable": "Responsable", "numero_empleados": "N° Empleados", "ventas_promedio": "Ventas Promedio", "capacidad_almacenamiento": "Cap. Almacenamiento"}


class TiendaController:
    def __init__(self, view):
        self.view = view
        self.model = TiendaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_tienda"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_tienda_val = parse_int(values.get("id_tienda", ""), LABELS["id_tienda"], allow_empty=not require_id)
        if require_id and id_tienda_val is None:
            raise ValueError("Seleccione o ingrese un id_tienda válido.")
        codigo_val = require_non_empty(values.get("codigo", ""), LABELS["codigo"])
        nombre_val = require_non_empty(values.get("nombre", ""), LABELS["nombre"])
        ubicacion_val = values.get("ubicacion", "").strip()
        tamanio_val = (parse_float(values.get("tamanio", ""), LABELS["tamanio"], allow_empty=True) if values.get("tamanio", "").strip() != "" else 0.0)
        fecha_apertura_val = parse_date_str(values.get("fecha_apertura", ""), LABELS["fecha_apertura"], allow_empty=True)
        horario_val = values.get("horario", "").strip()
        responsable_val = values.get("responsable", "").strip()
        numero_empleados_val = (parse_int(values.get("numero_empleados", ""), LABELS["numero_empleados"], allow_empty=True) if values.get("numero_empleados", "").strip() != "" else 0)
        ventas_promedio_val = (parse_float(values.get("ventas_promedio", ""), LABELS["ventas_promedio"], allow_empty=True) if values.get("ventas_promedio", "").strip() != "" else 0.0)
        capacidad_almacenamiento_val = (parse_int(values.get("capacidad_almacenamiento", ""), LABELS["capacidad_almacenamiento"], allow_empty=True) if values.get("capacidad_almacenamiento", "").strip() != "" else 0)
        return (id_tienda_val,), (codigo_val, nombre_val, ubicacion_val, tamanio_val, fecha_apertura_val, horario_val, responsable_val, numero_empleados_val, ventas_promedio_val, capacidad_almacenamiento_val,), (id_tienda_val, codigo_val, nombre_val, ubicacion_val, tamanio_val, fecha_apertura_val, horario_val, responsable_val, numero_empleados_val, ventas_promedio_val, capacidad_almacenamiento_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en tiendas.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en tiendas.")

    def delete(self):
        data = self.view.get_form_data()
        id_tienda_val = parse_int(data.get("id_tienda", ""), LABELS["id_tienda"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_tienda_val)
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
            "Reporte de Tiendas",
            "TIENDAS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_tiendas",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Tiendas",
            "TIENDAS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_tiendas",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
