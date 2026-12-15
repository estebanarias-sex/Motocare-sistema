from pathlib import Path
from fpdf import FPDF
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill


def _base_dir() -> Path:
    return Path(__file__).resolve().parent.parent


def _limpiar_texto_pdf(texto: object) -> str:
    s = "" if texto is None else str(texto)
    return s.encode("latin-1", errors="replace").decode("latin-1")


def exportar_orden_pdf(ruta_archivo: str, orden: dict, detalle: list[dict]) -> str:
    destino = Path(ruta_archivo)
    if destino.suffix.lower() != ".pdf":
        destino = destino.with_suffix(".pdf")
    destino.parent.mkdir(parents=True, exist_ok=True)

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    logo_path = _base_dir() / "assets" / "motocare.png"
    y_top = 12
    if logo_path.exists():
        try:
            pdf.image(str(logo_path), x=14, y=y_top, w=20)
        except Exception:
            pass

    pdf.set_xy(38, y_top)
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 8, _limpiar_texto_pdf("MOTOCARE — Comprobante de Orden de Servicio"), ln=True)

    pdf.set_xy(38, y_top + 8)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, _limpiar_texto_pdf("Taller de Mantenimiento y Diagnóstico de Motocicletas"), ln=True)

    pdf.ln(8)
    pdf.line(14, pdf.get_y(), 196, pdf.get_y())
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, _limpiar_texto_pdf("Datos de la Orden"), ln=True)

    pdf.set_font("Helvetica", "", 10)
    datos_enc = [
        (f"Orden #: {orden.get('id_orden', '')}", f"Fecha: {orden.get('fecha_orden', '')}"),
        (f"Estado: {orden.get('estado_orden', '')}", f"Motocicleta: {orden.get('id_moto', '')}"),
        (f"Propietario: {orden.get('propietario_nombre', '')}", f"Mecánico: {orden.get('mecanico_nombre', '')}"),
    ]
    for izq, der in datos_enc:
        pdf.cell(92, 6, _limpiar_texto_pdf(izq), border=0)
        pdf.cell(90, 6, _limpiar_texto_pdf(der), border=0, ln=True)

    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, _limpiar_texto_pdf("Detalle de Servicios"), ln=True)

    # Encabezados de tabla
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(230, 236, 245)
    pdf.cell(18, 8, "Ítem", border=1, fill=True, align="C")
    pdf.cell(104, 8, _limpiar_texto_pdf("Tipo de Servicio"), border=1, fill=True)
    pdf.cell(30, 8, "Precio Base", border=1, fill=True, align="R")
    pdf.cell(30, 8, "Subtotal", border=1, fill=True, align="R", ln=True)

    pdf.set_font("Helvetica", "", 10)
    total_calculado = 0.0
    for idx, item in enumerate(detalle, start=1):
        subtotal = float(item.get("subtotal", 0.0))
        precio_base = float(item.get("precio_base", subtotal))
        total_calculado += subtotal

        pdf.cell(18, 7, str(idx), border=1, align="C")
        pdf.cell(104, 7, _limpiar_texto_pdf(item.get("servicio_nombre", "")), border=1)
        pdf.cell(30, 7, f"${precio_base:,.2f}", border=1, align="R")
        pdf.cell(30, 7, f"${subtotal:,.2f}", border=1, align="R", ln=True)

    if not detalle:
        total_calculado = float(orden.get("total_orden", 0.0))
        pdf.cell(182, 7, _limpiar_texto_pdf("Sin líneas de detalle registradas."), border=1, align="C", ln=True)

    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(152, 8, "TOTAL ORDEN:", border=0, align="R")
    pdf.cell(30, 8, f"${total_calculado:,.2f}", border=1, align="R", ln=True)

    pdf.output(str(destino))
    return str(destino)


def exportar_ordenes_excel(
    ruta_archivo: str,
    ordenes: list[dict],
    fecha_inicio: str,
    fecha_fin: str,
) -> str:
    destino = Path(ruta_archivo)
    if destino.suffix.lower() != ".xlsx":
        destino = destino.with_suffix(".xlsx")
    destino.parent.mkdir(parents=True, exist_ok=True)

    wb = Workbook()
    ws = wb.active
    ws.title = "Ordenes de Servicio"

    ws["A1"] = "MotoCare — Reporte de Órdenes de Servicio"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = f"Rango de fechas: {fecha_inicio} a {fecha_fin}"
    ws["A2"].font = Font(italic=True, size=10)

    headers = [
        "Orden #",
        "Fecha",
        "Estado",
        "ID Moto",
        "Propietario",
        "Mecánico",
        "Total",
    ]
    header_row = 4
    header_fill = PatternFill(start_color="DCE6F1", end_color="DCE6F1", fill_type="solid")
    bold_font = Font(bold=True)

    for col_idx, h in enumerate(headers, start=1):
        cell = ws.cell(row=header_row, column=col_idx, value=h)
        cell.font = bold_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center" if col_idx in (1, 2, 4) else "left")

    current_row = header_row + 1
    total_general = 0.0

    for o in ordenes:
        total_ord = float(o.get("total_orden", 0.0))
        total_general += total_ord

        ws.cell(row=current_row, column=1, value=int(o["id_orden"])).alignment = Alignment(horizontal="center")
        ws.cell(row=current_row, column=2, value=str(o["fecha_orden"])).alignment = Alignment(horizontal="center")
        ws.cell(row=current_row, column=3, value=str(o["estado_orden"]))
        ws.cell(row=current_row, column=4, value=str(o["id_moto"])).alignment = Alignment(horizontal="center")
        ws.cell(row=current_row, column=5, value=str(o["propietario_nombre"]))
        ws.cell(row=current_row, column=6, value=str(o["mecanico_nombre"]))

        c_total = ws.cell(row=current_row, column=7, value=total_ord)
        c_total.number_format = "$#,##0.00"
        c_total.alignment = Alignment(horizontal="right")

        current_row += 1

    ws.cell(row=current_row, column=6, value="TOTAL GENERAL").font = bold_font
    ws.cell(row=current_row, column=6).alignment = Alignment(horizontal="right")

    c_sum = ws.cell(row=current_row, column=7, value=total_general)
    c_sum.font = bold_font
    c_sum.number_format = "$#,##0.00"
    c_sum.alignment = Alignment(horizontal="right")

    anchos = {
        "A": 12,
        "B": 14,
        "C": 14,
        "D": 14,
        "E": 24,
        "F": 24,
        "G": 16,
    }
    for col_letter, width in anchos.items():
        ws.column_dimensions[col_letter].width = width

    wb.save(str(destino))
    return str(destino)