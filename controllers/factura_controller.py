from models.factura_model import FacturaModel
from utils.validators import (
    require_non_empty,
    parse_int,
    parse_float,
    parse_datetime_str,
)
from utils.excel_export import export_to_excel
from utils.pdf_export import export_to_pdf
from utils.print_invoice import generate_invoice_pdf, open_or_print_file

HEADERS = [
    "ID Factura", "N° Factura", "Fecha Factura", "ID Cliente", "ID Orden",
    "Subtotal", "IVA", "Total", "Método Pago", "Estado Factura", "Observaciones"
]
FIELDS = [
    "FacturaID", "NumeroFactura", "FechaFactura", "ClienteID", "OrdenID",
    "Subtotal", "IVA", "Total", "MetodoPago", "EstadoFactura", "Observaciones"
]
LABELS = {
    "FacturaID": "ID Factura",
    "NumeroFactura": "N° Factura",
    "FechaFactura": "Fecha Factura",
    "ClienteID": "ID Cliente",
    "OrdenID": "ID Orden",
    "Subtotal": "Subtotal",
    "IVA": "IVA",
    "Total": "Total",
    "MetodoPago": "Método Pago",
    "EstadoFactura": "Estado Factura",
    "Observaciones": "Observaciones",
}


class FacturaController:
    def __init__(self, view):
        self.view = view
        self.model = FacturaModel()
        self._records_by_id = {}

    def load_all(self):
        rows = self.model.get_all()
        self._records_by_id = {str(r["FacturaID"]): r for r in rows}
        self.view.populate_table([[r.get(f) for f in FIELDS] for r in rows])

    def _validate_form(self, values: dict, require_id: bool = False):
        FacturaID_val = parse_int(values.get("FacturaID", ""), LABELS["FacturaID"], allow_empty=not require_id)
        if require_id and FacturaID_val is None:
            raise ValueError("Seleccione o ingrese un FacturaID válido.")
        NumeroFactura_val = require_non_empty(values.get("NumeroFactura", ""), LABELS["NumeroFactura"])
        FechaFactura_val = parse_datetime_str(values.get("FechaFactura", ""), LABELS["FechaFactura"], allow_empty=True)
        ClienteID_val = parse_int(values.get("ClienteID", ""), LABELS["ClienteID"], allow_empty=False)
        OrdenID_val = parse_int(values.get("OrdenID", ""), LABELS["OrdenID"], allow_empty=False)
        Subtotal_val = parse_float(values.get("Subtotal", ""), LABELS["Subtotal"], allow_empty=False)
        IVA_val = (
            parse_float(values.get("IVA", ""), LABELS["IVA"], allow_empty=True)
            if values.get("IVA", "").strip() != ""
            else None
        )
        Total_val = (
            parse_float(values.get("Total", ""), LABELS["Total"], allow_empty=True)
            if values.get("Total", "").strip() != ""
            else None
        )
        MetodoPago_val = values.get("MetodoPago", "").strip() or "Efectivo"
        EstadoFactura_val = values.get("EstadoFactura", "").strip() or "Pendiente"
        Observaciones_val = values.get("Observaciones", "").strip()
        if IVA_val is None:
            IVA_val = round(Subtotal_val * 0.19, 2)
        if Total_val is None:
            Total_val = round(Subtotal_val + IVA_val, 2)
        return (
            (FacturaID_val,),
            (
                NumeroFactura_val, FechaFactura_val, ClienteID_val, OrdenID_val,
                Subtotal_val, IVA_val, Total_val, MetodoPago_val, EstadoFactura_val, Observaciones_val,
            ),
            (
                FacturaID_val, NumeroFactura_val, FechaFactura_val, ClienteID_val, OrdenID_val,
                Subtotal_val, IVA_val, Total_val, MetodoPago_val, EstadoFactura_val, Observaciones_val,
            ),
        )

    def save(self):
        _, ins_payload, _ = self._validate_form(self.view.get_form_data(), require_id=False)
        self.model.insert(ins_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro guardado correctamente en Factura.")

    def update(self):
        _, _, upd_payload = self._validate_form(self.view.get_form_data(), require_id=True)
        self.model.update(upd_payload)
        self.load_all()
        self.view.clear_form()
        self.view.show_info("Registro actualizado correctamente en Factura.")

    def delete(self):
        data = self.view.get_form_data()
        FacturaID_val = parse_int(data.get("FacturaID", ""), LABELS["FacturaID"], allow_empty=False)
        if not self.view.confirm("¿Está seguro de eliminar el registro seleccionado?"):
            return
        self.model.delete(FacturaID_val)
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
        path = export_to_excel("Reporte de Facturas", "FACTURA", HEADERS, self.view.get_table_rows(), "reporte_factura")
        self.view.show_info(f"Archivo Excel generado en:\n{path}")

    def export_pdf(self):
        path = export_to_pdf("Reporte de Facturas", "FACTURA", HEADERS, self.view.get_table_rows(), "reporte_factura")
        self.view.show_info(f"Archivo PDF generado en:\n{path}")

    def _enrich_invoice_context(self, factura: dict):
        db = self.model.db
        cliente, tienda, venta, orden, despacho = {}, {}, {}, {}, {}
        detalles_orden = []

        cid = factura.get("ClienteID")
        if cid is not None and str(cid) != "":
            c_rows = db.execute_query("SELECT * FROM clientes WHERE id_cliente = %s", (cid,), fetch=True)
            if c_rows:
                cliente = c_rows[0]

        oid = factura.get("OrdenID")
        if oid is not None and str(oid) != "":
            o_rows = db.execute_query("SELECT * FROM ordenes_produccion WHERE id_orden = %s", (oid,), fetch=True)
            if o_rows:
                orden = o_rows[0]
            detalles_orden = db.execute_query(
                """
                SELECT d.id_detalle, d.id_orden, d.id_prenda, p.codigo, p.nombre AS prenda,
                       d.talla, d.color, d.cantidad, COALESCE(p.precio_venta, 0) AS precio_unitario
                FROM detalle_orden d
                LEFT JOIN prendas p ON d.id_prenda = p.id_prenda
                WHERE d.id_orden = %s
                ORDER BY d.id_detalle ASC
                """,
                (oid,),
                fetch=True,
            ) or []
            try:
                d_rows = db.execute_query(
                    "SELECT * FROM despachos WHERE id_orden = %s ORDER BY id_despacho DESC LIMIT 1",
                    (oid,),
                    fetch=True,
                )
                if d_rows:
                    despacho = d_rows[0]
            except Exception:
                pass

        if not despacho and cid is not None and str(cid) != "":
            try:
                d_rows = db.execute_query(
                    "SELECT * FROM despachos WHERE id_cliente = %s ORDER BY id_despacho DESC LIMIT 1",
                    (cid,),
                    fetch=True,
                )
                if d_rows:
                    despacho = d_rows[0]
            except Exception:
                pass

        if cid is not None and str(cid) != "":
            v_rows = db.execute_query(
                "SELECT * FROM ventas WHERE id_cliente = %s ORDER BY id_venta DESC LIMIT 1",
                (cid,),
                fetch=True,
            )
            if v_rows:
                venta = v_rows[0]
        if not venta:
            v_rows = db.execute_query("SELECT * FROM ventas ORDER BY id_venta DESC LIMIT 1", fetch=True)
            if v_rows:
                venta = v_rows[0]

        tid = venta.get("id_tienda")
        if tid is not None and str(tid) != "":
            t_rows = db.execute_query("SELECT * FROM tiendas WHERE id_tienda = %s", (tid,), fetch=True)
            if t_rows:
                tienda = t_rows[0]

        return cliente, tienda, venta, orden, despacho, detalles_orden

    def print_selected_invoice(self, send_to_printer: bool = False):
        fid = self.view.get_form_data().get("FacturaID", "").strip()
        if not fid or fid not in self._records_by_id:
            raise ValueError("Seleccione una factura de la tabla para generar/imprimir su PDF.")
        factura = self._records_by_id[fid]
        cliente, tienda, venta, orden, despacho, detalles_orden = self._enrich_invoice_context(factura)
        pdf_path = generate_invoice_pdf(
            factura,
            cliente=cliente,
            tienda=tienda,
            venta=venta,
            orden=orden,
            despacho=despacho,
            detalles_orden=detalles_orden,
        )
        open_or_print_file(pdf_path, send_to_printer=send_to_printer)
        self.view.show_info(f"Factura PDF generada en:\n{pdf_path}")
