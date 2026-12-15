import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer


def export_to_pdf(title: str, section_label: str, headers: list, rows: list, file_prefix: str) -> str:
    output_dir = os.path.join(os.getcwd(), "reportes_exportados")
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(output_dir, f"{file_prefix}_{timestamp}.pdf")

    doc = SimpleDocTemplate(
        file_path,
        pagesize=landscape(letter),
        leftMargin=24,
        rightMargin=24,
        topMargin=24,
        bottomMargin=24,
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Heading1"],
        fontSize=15,
        textColor=colors.HexColor("#1B365D"),
        spaceAfter=4,
    )
    sub_style = ParagraphStyle(
        "ReportSub",
        parent=styles["Normal"],
        fontSize=9,
        textColor=colors.HexColor("#4A5568"),
        spaceAfter=12,
    )
    cell_style = ParagraphStyle("CellText", parent=styles["Normal"], fontSize=7.5, leading=9)
    header_style = ParagraphStyle("HeaderText", parent=styles["Normal"], fontSize=8, leading=9.5, textColor=colors.white)

    elements = [
        Paragraph(f"DBventasRopaNathala - {title} ({section_label})", title_style),
        Paragraph(
            f"Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Total registros: {len(rows)}",
            sub_style,
        ),
        Spacer(1, 6),
    ]

    table_data = [[Paragraph(f"<b>{h}</b>", header_style) for h in headers]]
    for row in rows:
        table_data.append([Paragraph("" if val is None else str(val), cell_style) for val in row])

    avail_width = landscape(letter)[0] - 48
    col_width = avail_width / max(len(headers), 1)
    tbl = Table(table_data, colWidths=[col_width] * len(headers), repeatRows=1)
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1B365D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7FAFC")]),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E0")),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    elements.append(tbl)
    doc.build(elements)
    return file_path
