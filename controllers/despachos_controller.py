from models.despachos_model import DespachoModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf

HEADERS = [
    "ID Despacho", "ID Cliente", "ID Orden", "ID Venta", "Dirección",
    "País", "Departamento", "Ciudad", "Teléfono", "Número de Guía",
    "Empresa Transportadora", "Observación", "Estado Despacho", "Fecha Despacho"
]
FIELDS = [
    "id_despacho", "id_cliente", "id_orden", "id_venta", "direccion",
    "pais", "departamento", "ciudad", "telefono", "numero_guia",
    "empresa_transportadora", "observacion", "estado_despacho", "fecha_despacho"
]
LABELS = {
    "id_despacho": "ID Despacho",
    "id_cliente": "Cliente",
    "id_orden": "Orden Producción",
    "id_venta": "Venta Asociada",
    "direccion": "Dirección",
    "pais": "País",
    "departamento": "Departamento",
    "ciudad": "Ciudad",
    "telefono": "Teléfono",
    "numero_guia": "Número de Guía",
    "empresa_transportadora": "Empresa Transportadora",
    "observacion": "Observación",
    "estado_despacho": "Estado Despacho",
    "fecha_despacho": "Fecha Despacho",
}


class DespachoController:
    def __init__(self, view):
        self.view = view
        self.model = DespachoModel()

    def load_all(self):
        rows = self.model.get_all()
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])
        self.view.populate_order_details([])

    def load_selected_order_details(self):
        data = self.view.get_form_data()
        oid = parse_int(data.get("id_orden", ""), LABELS["id_orden"], allow_empty=True)
        if not oid:
            self.view.populate_order_details([])
            return
        details = self.model.get_order_details(oid)
        self.view.populate_order_details([
            [
                d.get("id_detalle"),
                d.get("codigo"),
                d.get("prenda"),
                d.get("talla"),
                d.get("color"),
                d.get("cantidad"),
            ]
            for d in details
        ])

    def _validate_form(self, values: dict, require_id: bool = False):
        id_despacho_val = parse_int(values.get("id_despacho", ""), LABELS["id_despacho"], allow_empty=not require_id)
        if require_id and id_despacho_val is None:
            raise ValueError("Seleccione un despacho de la tabla para actualizar.")
        id_cliente_val = parse_int(values.get("id_cliente", ""), LABELS["id_cliente"], allow_empty=False)
        id_orden_val = parse_int(values.get("id_orden", ""), LABELS["id_orden"], allow_empty=False)
        id_venta_val = parse_int(values.get("id_venta", ""), LABELS["id_venta"], allow_empty=True)
        direccion_val = require_non_empty(values.get("direccion", ""), LABELS["direccion"])
        pais_val = values.get("pais", "").strip() or "Colombia"
        departamento_val = require_non_empty(values.get("departamento", ""), LABELS["departamento"])
        ciudad_val = require_non_empty(values.get("ciudad", ""), LABELS["ciudad"])
        observacion_val = values.get("observacion", "").strip()
        telefono_val = require_non_empty(values.get("telefono", ""), LABELS["telefono"])
        numero_guia_val = values.get("numero_guia", "").strip() or None
        empresa_transp_val = values.get("empresa_transportadora", "").strip() or None
        estado_val = values.get("estado_despacho", "").strip() or "Pendiente"
        fecha_val = parse_datetime_str(values.get("fecha_despacho", ""), LABELS["fecha_despacho"], allow_empty=True)

        ins_payload = (
            id_cliente_val, id_orden_val, id_venta_val, direccion_val,
            pais_val, departamento_val, ciudad_val, observacion_val,
            telefono_val, numero_guia_val, empresa_transp_val, estado_val, fecha_val
        )
        upd_payload = (id_despacho_val,) + ins_payload
        return (id_despacho_val,), ins_payload, upd_payload

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Despacho registrado correctamente.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Despacho actualizado correctamente.")

    def delete(self):
        data = self.view.get_form_data()
        id_val = parse_int(data.get("id_despacho", ""), LABELS["id_despacho"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el despacho seleccionado?"):
            return
        self.model.delete(id_val)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Despacho eliminado correctamente.")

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
        path = export_to_excel("Reporte de Despachos", "DESPACHOS", HEADERS, self.view.get_table_rows(), "reporte_despachos")
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf("Reporte de Despachos", "DESPACHOS", HEADERS, self.view.get_table_rows(), "reporte_despachos")
        self.view.show_info(f"Archivo PDF generado en:\n{path}")
