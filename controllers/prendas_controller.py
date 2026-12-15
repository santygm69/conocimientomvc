import json
import os
from models.prendas_model import PrendaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf
from utils.storage import get_imagenes_dir

HEADERS = ["ID Prenda", "Código", "Nombre", "Categoría", "Línea", "Temporada", "Descripción", "Precio Venta", "ID Diseñador"]
FIELDS = ["id_prenda", "codigo", "nombre", "categoria", "linea", "temporada", "descripcion", "precio_venta", "id_disenador"]
LABELS = {"id_prenda": "ID Prenda", "codigo": "Código", "nombre": "Nombre", "categoria": "Categoría", "linea": "Línea", "temporada": "Temporada", "descripcion": "Descripción", "precio_venta": "Precio Venta", "id_disenador": "ID Diseñador"}


class PrendaController:
    def __init__(self, view):
        self.view = view
        self.model = PrendaModel()
        self._records_by_id = {}
        self._image_by_prenda = {}

    def _index_file_path(self) -> str:
        return os.path.join(get_imagenes_dir(), "prendas_imagenes.json")

    def _load_image_index(self) -> dict:
        p = self._index_file_path()
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def _save_image_index(self):
        p = self._index_file_path()
        with open(p, "w", encoding="utf-8") as f:
            json.dump(self._image_by_prenda, f, indent=2)

    def get_image_for_prenda(self, id_prenda) -> str:
        return self._image_by_prenda.get(str(id_prenda), "")

    def load_all(self):
        self._image_by_prenda = self._load_image_index()
        rows = self.model.get_all()
        self._records_by_id = {str(r["id_prenda"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_prenda_val = parse_int(values.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=not require_id)
        if require_id and id_prenda_val is None:
            raise ValueError("Seleccione o ingrese un id_prenda válido.")
        codigo_val = require_non_empty(values.get("codigo", ""), LABELS["codigo"])
        nombre_val = require_non_empty(values.get("nombre", ""), LABELS["nombre"])
        categoria_val = values.get("categoria", "").strip()
        linea_val = values.get("linea", "").strip()
        temporada_val = values.get("temporada", "").strip()
        descripcion_val = values.get("descripcion", "").strip()
        precio_venta_val = (
            parse_float(values.get("precio_venta", ""), LABELS["precio_venta"], allow_empty=True)
            if values.get("precio_venta", "").strip() != ""
            else 0.0
        )
        id_disenador_val = parse_int(values.get("id_disenador", ""), LABELS["id_disenador"], allow_empty=True)
        return (
            (id_prenda_val,),
            (codigo_val, nombre_val, categoria_val, linea_val, temporada_val, descripcion_val, precio_venta_val, id_disenador_val),
            (id_prenda_val, codigo_val, nombre_val, categoria_val, linea_val, temporada_val, descripcion_val, precio_venta_val, id_disenador_val),
        )

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        rows = self.model.get_all()
        if rows:
            newest_id = str(max(int(r["id_prenda"]) for r in rows if r.get("id_prenda") is not None))
            img_path = self.view.get_selected_image_path() if hasattr(self.view, "get_selected_image_path") else ""
            if img_path:
                self._image_by_prenda[newest_id] = img_path
                self._save_image_index()
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en prendas.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        pid = str(upd_payload[0])
        img_path = self.view.get_selected_image_path() if hasattr(self.view, "get_selected_image_path") else ""
        if img_path:
            self._image_by_prenda[pid] = img_path
            self._save_image_index()
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en prendas.")

    def delete(self):
        data = self.view.get_form_data()
        id_prenda_val = parse_int(data.get("id_prenda", ""), LABELS["id_prenda"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(id_prenda_val)
        self._image_by_prenda.pop(str(id_prenda_val), None)
        self._save_image_index()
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
            "Reporte de Prendas",
            "PRENDAS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_prendas",
        )
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf(
            "Reporte de Prendas",
            "PRENDAS",
            HEADERS,
            self.view.get_table_rows(),
            "reporte_prendas",
        )
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
