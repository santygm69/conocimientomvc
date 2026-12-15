from models.materiales_model import MaterialModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_date_str,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = ["ID Material", "Código", "Tipo", "Nombre", "Descripción", "Composición", "Origen", "Proveedor", "Unidad Medida", "Precio Unitario", "Tiempo Abast. (días)", "Stock Mínimo"]
FIELDS = ["id_material", "codigo", "tipo", "nombre", "descripcion", "composicion", "origen", "proveedor", "unidad_medida", "precio_unitario", "tiempo_abastecimiento", "stock_minimo"]
LABELS = {"id_material": "ID Material", "codigo": "Código", "tipo": "Tipo", "nombre": "Nombre", "descripcion": "Descripción", "composicion": "Composición", "origen": "Origen", "proveedor": "Proveedor", "unidad_medida": "Unidad Medida", "precio_unitario": "Precio Unitario", "tiempo_abastecimiento": "Tiempo Abast. (días)", "stock_minimo": "Stock Mínimo"}


class MaterialController:
    def __init__(self, view):
        self.view = view
        self.model = MaterialModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_material"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_material_val = parse_int(values.get("id_material", ""), LABELS["id_material"], allow_empty=not require_id)
        if require_id and id_material_val is None:
            raise ValueError("Seleccione o ingrese un id_material válido.")
        codigo_val = require_non_empty(values.get("codigo", ""), LABELS["codigo"])
        tipo_val = values.get("tipo", "").strip()
        nombre_val = require_non_empty(values.get("nombre", ""), LABELS["nombre"])
        descripcion_val = values.get("descripcion", "").strip()
        composicion_val = values.get("composicion", "").strip()
        origen_val = values.get("origen", "").strip()
        proveedor_val = values.get("proveedor", "").strip()
        unidad_medida_val = values.get("unidad_medida", "").strip()
        precio_unitario_val = (parse_float(values.get("precio_unitario", ""), LABELS["precio_unitario"], allow_empty=True) if values.get("precio_unitario", "").strip() != "" else 0.0)
        tiempo_abastecimiento_val = (parse_int(values.get("tiempo_abastecimiento", ""), LABELS["tiempo_abastecimiento"], allow_empty=True) if values.get("tiempo_abastecimiento", "").strip() != "" else 0)
        stock_minimo_val = (parse_int(values.get("stock_minimo", ""), LABELS["stock_minimo"], allow_empty=True) if values.get("stock_minimo", "").strip() != "" else 0)
        return (id_material_val,), (codigo_val, tipo_val, nombre_val, descripcion_val, composicion_val, origen_val, proveedor_val, unidad_medida_val, precio_unitario_val, tiempo_abastecimiento_val, stock_minimo_val,), (id_material_val, codigo_val, tipo_val, nombre_val, descripcion_val, composicion_val, origen_val, proveedor_val, unidad_medida_val, precio_unitario_val, tiempo_abastecimiento_val, stock_minimo_val,)

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en materiales.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en materiales.")

    def delete(self):
        data = self.view.get_form_data()
        id_material_val = parse_int(data.get("id_material", ""), LABELS["id_material"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_material_val)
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
            "Reporte de Materiales",
            "MATERIALES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_materiales",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Materiales",
            "MATERIALES",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_materiales",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
