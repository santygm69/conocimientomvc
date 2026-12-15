from models.inventario_tienda_model import InventarioTiendaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Inventario", "ID Tienda", "ID Prenda", "ID Talla", "ID Color", "Cantidad", "Ubicación Tienda", "Precio Actual", "Fecha Reposición"]
FIELDS = ["id_inventario", "id_tienda", "id_prenda", "id_talla", "id_color", "cantidad", "ubicacion_tienda", "precio_actual", "fecha_reposicion"]
LABELS = {"id_inventario": "ID Inventario", "id_tienda": "ID Tienda", "id_prenda": "ID Prenda", "id_talla": "ID Talla", "id_color": "ID Color", "cantidad": "Cantidad", "ubicacion_tienda": "Ubicación Tienda", "precio_actual": "Precio Actual", "fecha_reposicion": "Fecha Reposición"}


class InventarioTiendaController:
    def __init__(self, view):
        self.view = view
        self.model = InventarioTiendaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_inventario"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_inventario_val = parse_int(values.get("id_inventario", ""), LABELS["id_inventario"], allow_empty=not require_id)
        if require_id and id_inventario_val is None:
            raise ValueError("Seleccione o ingrese un id_inventario válido.")
        id_tienda_val = parse_int(values.get("id_tienda", ""), LABELS["id_tienda"], allow_empty=False)
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        id_talla_val = parse_int(values.get("id_talla", ""), LABELS["id_talla"], allow_empty=False)
        id_color_val = parse_int(values.get("id_color", ""), LABELS["id_color"], allow_empty=False)
        cantidad_val = parse_int(values.get("cantidad", ""), LABELS["cantidad"], allow_empty=False)
        ubicacion_tienda_val = values.get("ubicacion_tienda", "").strip()
        precio_actual_val = (parse_float(values.get("precio_actual", ""), LABELS["precio_actual"], allow_empty=True) if values.get("precio_actual", "").strip() != "" else 0.0)
        fecha_reposicion_val = parse_date_str(values.get("fecha_reposicion", ""), LABELS["fecha_reposicion"], allow_empty=True)
        return (id_inventario_val,), (id_tienda_val, id_prenda_val, id_talla_val, id_color_val, cantidad_val, ubicacion_tienda_val, precio_actual_val, fecha_reposicion_val,), (id_inventario_val, id_tienda_val, id_prenda_val, id_talla_val, id_color_val, cantidad_val, ubicacion_tienda_val, precio_actual_val, fecha_reposicion_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en inventario_tienda.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en inventario_tienda.")

    def delete(self):
        data = self.view.get_form_data()
        id_inventario_val = parse_int(data.get("id_inventario", ""), LABELS["id_inventario"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_inventario_val)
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
            "Reporte de Inventario",
            "INVENTARIO_TIENDA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_inventario_tienda",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Inventario",
            "INVENTARIO_TIENDA",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_inventario_tienda",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
