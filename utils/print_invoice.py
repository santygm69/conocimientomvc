import os
import sys
import subprocess
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer


def generate_invoice_pdf(
    factura: dict,
    cliente: dict = None,
    tienda: dict = None,
    venta: dict = None,
    orden: dict = None,
    despacho: dict = None,
    detalles_orden: list = None,
) -> str:
    output_dir = os.path.join(os.getcwd(), "reportes_exportados")
    os.makedirs(output_dir, exist_ok=True)
    num_fac = str(factura.get("NumeroFactura", "SIN_NUM")).replace("/", "-").replace(" ", "_")
    file_path = os.path.join(output_dir, f"Factura_{num_fac}.pdf")

    doc = SimpleDocTemplate(file_path, pagesize=letter, leftMargin=32, rightMargin=32, topMargin=32, bottomMargin=32)
    styles = getSampleStyleSheet()
    sec_title = ParagraphStyle("SecTitle", parent=styles["Heading3"], fontSize=10, textColor=colors.HexColor("#1B365D"), spaceAfter=4)

    cliente = cliente or {}
    tienda = tienda or {}
    venta = venta or {}
    orden = orden or {}
    despacho = despacho or {}
    detalles_orden = detalles_orden or []

    vendedor = venta.get("vendedor") or factura.get("Vendedor") or "No especificado"
    tienda_nombre = tienda.get("nombre") or factura.get("Tienda") or "Tienda Principal"
    if tienda.get("ubicacion"):
        tienda_nombre += f" ({tienda.get('ubicacion')})"

    cliente_nombre = cliente.get("nombre") or factura.get("Cliente") or "Cliente"
    cliente_doc = cliente.get("documento") or "N/A"
    cliente_tel = cliente.get("telefono") or "N/A"
    cliente_correo = cliente.get("correo") or "N/A"
    orden_num = orden.get("numero_orden") or f"ID #{factura.get('OrdenID', '')}"

    elements = [
        Paragraph("<b>ROPA NATHALA - COMPROBANTE DE FACTURA</b>", styles["Title"]),
        Spacer(1, 6),
        Paragraph(
            f"<b>N° Factura:</b> {factura.get('NumeroFactura', '')} &nbsp;&nbsp;|&nbsp;&nbsp; "
            f"<b>Fecha:</b> {factura.get('FechaFactura', '')} &nbsp;&nbsp;|&nbsp;&nbsp; "
            f"<b>Estado:</b> {factura.get('EstadoFactura', '')}",
            styles["Normal"],
        ),
        Paragraph(
            f"<b>Orden Producción:</b> {orden_num} &nbsp;&nbsp;|&nbsp;&nbsp; "
            f"<b>Método de Pago:</b> {factura.get('MetodoPago', '')}",
            styles["Normal"],
        ),
        Spacer(1, 10),
    ]

    info_data = [
        ["DATOS DEL CLIENTE", "DATOS DE TIENDA Y VENDEDOR"],
        [
            f"Nombre: {cliente_nombre}\n"
            f"ID Cliente: {factura.get('ClienteID', '')}\n"
            f"Documento: {cliente_doc}\n"
            f"Teléfono: {cliente_tel}\n"
            f"Correo: {cliente_correo}",
            f"Tienda: {tienda_nombre}\n"
            f"Vendedor: {vendedor}\n"
            f"Transacción: {venta.get('numero_transaccion') or 'N/A'}\n"
            f"Tipo Entrega: {'Despacho a domicilio' if despacho else 'Entrega física en tienda'}",
        ],
    ]
    info_tbl = Table(info_data, colWidths=[274, 274])
    info_tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2C5282")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("LEADING", (0, 1), (-1, 1), 12),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#F7FAFC")),
                ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E0")),
                ("PADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    elements.append(info_tbl)
    elements.append(Spacer(1, 10))

    if despacho:
        desp_data = [
            ["DATOS DEL DESPACHO"],
            [
                f"Dirección: {despacho.get('direccion', 'N/A')}   |   "
                f"País: {despacho.get('pais', 'Colombia')}   |   "
                f"Departamento: {despacho.get('departamento', 'N/A')}   |   "
                f"Ciudad: {despacho.get('ciudad', 'N/A')}\n"
                f"Teléfono de contacto: {despacho.get('telefono', 'N/A')}   |   "
                f"Estado Despacho: {despacho.get('estado_despacho', 'Pendiente')}\n"
                f"Observación: {despacho.get('observacion') or 'Sin observaciones'}"
            ],
        ]
    else:
        desp_data = [
            ["DATOS DEL DESPACHO / ENTREGA"],
            ["Modalidad: Entrega física directa en punto de venta (sin despacho a domicilio)."],
        ]
    desp_tbl = Table(desp_data, colWidths=[548])
    desp_tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#285E61")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("LEADING", (0, 1), (-1, 1), 12),
                ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#E6FFFA")),
                ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#81E6D9")),
                ("PADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    elements.append(desp_tbl)
    elements.append(Spacer(1, 12))

    elements.append(Paragraph("DETALLES DE LA ORDEN", sec_title))
    if detalles_orden:
        det_rows = [["Cód. Prenda", "Prenda / Producto", "Talla", "Color", "Cantidad", "P. Unitario", "Subtotal"]]
        for d in detalles_orden:
            cant = int(d.get("cantidad") or 0)
            p_unit = float(d.get("precio_unitario") or d.get("precio_venta") or 0)
            sub_d = float(d.get("subtotal") or (cant * p_unit))
            det_rows.append([
                str(d.get("codigo") or d.get("id_prenda") or ""),
                str(d.get("prenda") or d.get("nombre") or ""),
                str(d.get("talla") or ""),
                str(d.get("color") or ""),
                str(cant),
                f"$ {p_unit:,.2f}",
                f"$ {sub_d:,.2f}",
            ])
        det_tbl = Table(det_rows, colWidths=[68, 168, 52, 68, 52, 70, 70])
        det_tbl.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1B365D")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8),
                    ("ALIGN", (4, 1), (-1, -1), "RIGHT"),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7FAFC")]),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E0")),
                    ("PADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        elements.append(det_tbl)
    else:
        elements.append(Paragraph("No se encontraron ítems registrados en detalle_orden para esta orden.", styles["Italic"]))

    elements.append(Spacer(1, 12))

    vals_data = [
        ["Concepto", "Valor"],
        ["Subtotal", f"$ {float(factura.get('Subtotal') or 0):,.2f}"],
        ["IVA", f"$ {float(factura.get('IVA') or 0):,.2f}"],
        ["TOTAL A PAGAR", f"$ {float(factura.get('Total') or 0):,.2f}"],
    ]
    tbl = Table(vals_data, colWidths=[368, 180])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1B365D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
                ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#EDF2F7")),
                ("ALIGN", (1, 1), (1, -1), "RIGHT"),
                ("GRID", (0, 0), (-1, -1), 0.6, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    elements.append(tbl)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(f"<b>Observaciones:</b> {factura.get('Observaciones', '')}", styles["Normal"]))
    elements.append(Spacer(1, 14))
    elements.append(Paragraph(f"Documento emitido el {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Italic"]))

    doc.build(elements)
    return file_path


def open_or_print_file(file_path: str, send_to_printer: bool = False):
    if sys.platform.startswith("win"):
        if send_to_printer:
            os.startfile(file_path, "print")
        else:
            os.startfile(file_path)
    elif sys.platform == "darwin":
        cmd = ["lpr", file_path] if send_to_printer else ["open", file_path]
        subprocess.Popen(cmd)
    else:
        cmd = ["lp", file_path] if send_to_printer else ["xdg-open", file_path]
        subprocess.Popen(cmd)
