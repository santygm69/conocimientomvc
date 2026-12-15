import os
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def export_to_excel(title: str, sheet_name: str, headers: list, rows: list, file_prefix: str) -> str:
    output_dir = os.path.join(os.getcwd(), "reportes_exportados")
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(output_dir, f"{file_prefix}_{timestamp}.xlsx")

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet_name[:31]

    title_font = Font(name="Segoe UI", size=14, bold=True, color="FFFFFF")
    title_fill = PatternFill(start_color="1B365D", end_color="1B365D", fill_type="solid")
    sub_font = Font(name="Segoe UI", size=9, italic=True, color="333333")
    header_font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="2C5282", end_color="2C5282", fill_type="solid")
    zebra_fill = PatternFill(start_color="F0F4F8", end_color="F0F4F8", fill_type="solid")
    thin_border = Border(
        left=Side(style="thin", color="CBD5E0"),
        right=Side(style="thin", color="CBD5E0"),
        top=Side(style="thin", color="CBD5E0"),
        bottom=Side(style="thin", color="CBD5E0"),
    )

    num_cols = max(len(headers), 1)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=num_cols)
    ws.cell(row=1, column=1, value=f"DBventasRopaNathala - {title}").font = title_font
    ws.cell(row=1, column=1).fill = title_fill
    ws.cell(row=1, column=1).alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=num_cols)
    ws.cell(
        row=2,
        column=1,
        value=f"Generado el: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Total registros: {len(rows)}",
    ).font = sub_font
    ws.cell(row=2, column=1).alignment = Alignment(horizontal="right", vertical="center")
    ws.row_dimensions[2].height = 18

    header_row = 4
    ws.row_dimensions[header_row].height = 22
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=header_row, column=col_idx, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border

    for r_idx, row in enumerate(rows, start=header_row + 1):
        for c_idx, val in enumerate(row, start=1):
            clean_val = "" if val is None else str(val)
            cell = ws.cell(row=r_idx, column=c_idx, value=clean_val)
            cell.font = Font(name="Segoe UI", size=9)
            cell.border = thin_border
            cell.alignment = Alignment(vertical="center")
            if r_idx % 2 == 1:
                cell.fill = zebra_fill

    for col_idx in range(1, num_cols + 1):
        col_letter = get_column_letter(col_idx)
        max_len = len(str(headers[col_idx - 1]))
        for r_idx in range(header_row + 1, header_row + 1 + len(rows)):
            v = ws.cell(row=r_idx, column=col_idx).value
            if v:
                max_len = max(max_len, min(len(str(v)), 45))
        ws.column_dimensions[col_letter].width = max_len + 4

    ws.freeze_panes = f"A{header_row + 1}"
    wb.save(file_path)
    return file_path
