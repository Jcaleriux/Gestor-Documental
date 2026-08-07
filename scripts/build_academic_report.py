from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "docs" / "practica_analisis_sistemas"
OUTPUT_DIR = SOURCE_DIR / "entregables"
ASSET_DIR = OUTPUT_DIR / "_diagramas"
DOCX_PATH = OUTPUT_DIR / "SendaDocs_Informe_Tecnico_APA7_Borrador.docx"

FONT = "Times New Roman"
INK = "111111"
MUTED = "5E6470"
BLUE = "1F4E79"
LIGHT_BLUE = "EAF2F8"
LIGHT_GRAY = "F2F4F7"
TABLE_WIDTH_DXA = 9360

SOURCE_FILES = [
    ("Contexto, negocio y alcance", "02_definicion_del_negocio.md"),
    ("Gestión del proyecto con Scrum", "03_plan_scrum_y_backlog_jira.md"),
    ("Requisitos y criterios de aceptación", "04_requisitos_y_criterios_aceptacion.md"),
    ("Casos de uso y flujo de datos", "05_casos_de_uso_y_flujo_datos.md"),
    ("Factibilidad, presupuesto, riesgos y métricas", "06_factibilidad_presupuesto_riesgos_metricas.md"),
    ("Modelado técnico, arquitectura y despliegue", "07_modelado_tecnico_arquitectura_despliegue.md"),
    ("Mejora funcional del Dashboard", "01_mejora_dashboard_graficos.md"),
    ("Pruebas, calidad y rendimiento", "08_reporte_pruebas_calidad_rendimiento.md"),
]

SKIP_SECTION_FRAGMENTS = (
    "control del artefacto",
    "control del entregable",
    "definition of done",
    "validaciones de consistencia",
)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for edge, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_table_geometry(table, widths):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.first_child_found_in("w:tblW")
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")

    tbl_ind = tbl_pr.first_child_found_in("w:tblInd")
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")

    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        grid_col = OxmlElement("w:gridCol")
        grid_col.set(qn("w:w"), str(width))
        grid.append(grid_col)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            width = widths[min(idx, len(widths) - 1)]
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.first_child_found_in("w:tcW")
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")
            cell.width = Inches(width / 1440)
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def set_run_font(run, size=12, bold=None, italic=None, color=INK):
    run.font.name = FONT
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), FONT)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), FONT)
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def set_cell_text(cell, text, header=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if header else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(clean_inline(text))
    set_run_font(run, size=8.5, bold=header)
    if header:
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), LIGHT_GRAY)
        cell._tc.get_or_add_tcPr().append(shd)


def add_page_field(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, text, end])
    set_run_font(run, size=12)


def configure_document(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.right_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.header_distance = Inches(0.5)
    section.footer_distance = Inches(0.5)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal._element.rPr.rFonts.set(qn("w:ascii"), FONT)
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE

    heading_specs = {
        "Heading 1": (12, 18, 6, WD_ALIGN_PARAGRAPH.CENTER),
        "Heading 2": (12, 12, 6, WD_ALIGN_PARAGRAPH.LEFT),
        "Heading 3": (12, 10, 4, WD_ALIGN_PARAGRAPH.LEFT),
    }
    for name, (size, before, after, align) in heading_specs.items():
        style = doc.styles[name]
        style.font.name = FONT
        style._element.rPr.rFonts.set(qn("w:ascii"), FONT)
        style._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(INK)
        style.paragraph_format.alignment = align
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE

    for name in ("List Bullet", "List Number"):
        style = doc.styles[name]
        style.font.name = FONT
        style._element.rPr.rFonts.set(qn("w:ascii"), FONT)
        style._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        style.font.size = Pt(12)
        style.paragraph_format.left_indent = Inches(0.5)
        style.paragraph_format.first_line_indent = Inches(-0.25)
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(0)
        style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.DOUBLE

    add_page_field(section.header.paragraphs[0])
    footer_p = section.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer_run = footer_p.add_run("SendaDocs - Análisis de Sistemas - Borrador para revisión")
    set_run_font(footer_run, size=8, color=MUTED)

    settings = doc.settings._element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings.append(update_fields)


def add_title_page(doc):
    for _ in range(5):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    run = p.add_run("SendaDocs")
    set_run_font(run, size=16, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(30)
    run = p.add_run("Análisis, formalización y planificación de un sistema de gestión documental")
    set_run_font(run, size=14, bold=True)

    lines = [
        "José Antonio Ramírez Calero",
        "José Sosa",
        "Universidad Politécnica Internacional",
        "Curso: Análisis de Sistemas",
        "Docente: Javier Mata Guerrero",
        "4 de agosto de 2026",
    ]
    for line in lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        set_run_font(p.add_run(line), size=12)
    doc.add_page_break()


def add_toc(doc):
    doc.add_paragraph("Tabla de contenido", style="Heading 1")
    entries = [
        ("Introducción", "4"),
        ("Contexto, negocio y alcance", "5"),
        ("Gestión del proyecto con Scrum", "11"),
        ("Requisitos y criterios de aceptación", "17"),
        ("Casos de uso y flujo de datos", "26"),
        ("Factibilidad, presupuesto, riesgos y métricas", "33"),
        ("Modelado técnico, arquitectura y despliegue", "43"),
        ("Pruebas, calidad y rendimiento", "55"),
        ("Conclusiones y recomendaciones", "62"),
        ("Referencias", "63"),
        ("Anexos", "64"),
    ]
    table = doc.add_table(rows=0, cols=2)
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.columns[0].width = Inches(6.1)
    table.columns[1].width = Inches(0.4)
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        border = OxmlElement(f"w:{edge}")
        border.set(qn("w:val"), "nil")
        borders.append(border)
    tbl_pr.append(borders)
    for title, page in entries:
        cells = table.add_row().cells
        cells[0].width = Inches(6.1)
        cells[1].width = Inches(0.4)
        left = cells[0].paragraphs[0]
        right = cells[1].paragraphs[0]
        right.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for paragraph in (left, right):
            paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            paragraph.paragraph_format.space_before = Pt(0)
            paragraph.paragraph_format.space_after = Pt(4)
        set_run_font(left.add_run(title), size=11)
        set_run_font(right.add_run(page), size=11)
    doc.add_page_break()


def add_abstract(doc):
    doc.add_paragraph("Resumen", style="Heading 1")
    text = (
        "SendaDocs es un sistema interno para gestionar documentos de compra y su recorrido "
        "operativo en una organización multisociedad. Esta práctica analiza un producto "
        "existente, formaliza su problema de negocio, requisitos, casos de uso, factibilidad, "
        "arquitectura y calidad, y organiza el trabajo con Scrum. La evidencia del repositorio "
        "confirma un frontend React y Vite, un backend Node.js y Express, PostgreSQL y "
        "almacenamiento local de archivos. La propuesta futura en Azure se mantiene separada "
        "del estado actual. Las verificaciones ejecutadas aprobaron 335 pruebas de backend y "
        "296 de frontend, además de compilación, análisis estático e inspección de la base "
        "local. El resultado es una base técnica y académica trazable para la entrega final."
    )
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Inches(0.5)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Inches(0.5)
    run = p.add_run(
        "Palabras clave: gestión documental, facturas electrónicas, flujo de aprobación, "
        "Scrum, trazabilidad, arquitectura de software."
    )
    set_run_font(run, size=12, italic=True)
    doc.add_page_break()


def clean_inline(text):
    text = text.strip()
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = text.replace("<br>", " ").replace("<br/>", " ")
    return re.sub(r"\s+", " ", text).strip()


def parse_table(lines, start):
    rows = []
    idx = start
    while idx < len(lines) and lines[idx].lstrip().startswith("|"):
        row = [clean_inline(x) for x in lines[idx].strip().strip("|").split("|")]
        rows.append(row)
        idx += 1
    if len(rows) >= 2 and all(re.fullmatch(r":?-{3,}:?", x.replace(" ", "")) for x in rows[1]):
        rows.pop(1)
    return rows, idx


def table_widths(rows):
    cols = max(len(row) for row in rows)
    headers = [cell.strip().lower() for cell in rows[0]]
    if cols == 8 and {"id", "riesgo", "responsable"}.issubset(headers):
        return [560, 1650, 620, 620, 720, 1900, 1980, 1310]

    weights = []
    for col in range(cols):
        lengths = [len(row[col]) if col < len(row) else 0 for row in rows[:40]]
        weights.append(max(6, min(45, max(lengths, default=6))))
    minimum = 600
    available = TABLE_WIDTH_DXA - minimum * cols
    total = sum(weights)
    widths = [minimum + round(available * weight / total) for weight in weights]
    delta = TABLE_WIDTH_DXA - sum(widths)
    widths[-1] += delta
    return widths


def add_markdown_table(doc, rows):
    if not rows:
        return
    cols = max(len(row) for row in rows)
    normalized = [row + [""] * (cols - len(row)) for row in rows]
    table = doc.add_table(rows=len(normalized), cols=cols)
    table.style = "Table Grid"
    for r_idx, row in enumerate(normalized):
        for c_idx, value in enumerate(row):
            set_cell_text(table.cell(r_idx, c_idx), value, header=r_idx == 0)
    set_repeat_table_header(table.rows[0])
    set_table_geometry(table, table_widths(normalized))
    after = doc.add_paragraph()
    after.paragraph_format.space_after = Pt(4)
    after.paragraph_format.line_spacing = 1.0


def add_figure(doc, image_path, caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(image_path), width=Inches(6.25))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(4)
    cap.paragraph_format.space_after = Pt(8)
    cap.paragraph_format.line_spacing = 1.0
    run = cap.add_run(caption)
    set_run_font(run, size=10, italic=True)


def add_markdown(doc, path, chapter_title, figures):
    doc.add_paragraph(chapter_title, style="Heading 1")
    lines = path.read_text(encoding="utf-8").splitlines()
    idx = 1
    skip_level = None
    in_code = False
    paragraph_buffer = []

    def flush_paragraph():
        nonlocal paragraph_buffer
        if not paragraph_buffer:
            return
        text = clean_inline(" ".join(paragraph_buffer))
        if text:
            p = doc.add_paragraph(text)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Inches(0.5)
        paragraph_buffer = []

    while idx < len(lines):
        raw = lines[idx].rstrip()
        stripped = raw.strip()

        if stripped.startswith("```"):
            flush_paragraph()
            in_code = not in_code
            idx += 1
            continue
        if in_code:
            idx += 1
            continue

        heading_match = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if heading_match:
            flush_paragraph()
            level = len(heading_match.group(1))
            heading = clean_inline(heading_match.group(2))
            heading_lower = heading.lower()
            if any(fragment in heading_lower for fragment in SKIP_SECTION_FRAGMENTS):
                skip_level = level
                idx += 1
                continue
            if skip_level is not None:
                if level <= skip_level:
                    skip_level = None
                else:
                    idx += 1
                    continue
            style = "Heading 2" if level == 2 else "Heading 3"
            doc.add_paragraph(heading, style=style)
            figure = figures.get(heading)
            if figure:
                add_figure(doc, figure[0], figure[1])
            idx += 1
            continue

        if skip_level is not None:
            idx += 1
            continue

        if stripped.startswith("|"):
            flush_paragraph()
            rows, idx = parse_table(lines, idx)
            add_markdown_table(doc, rows)
            continue

        bullet_match = re.match(r"^[-*]\s+(.+)$", stripped)
        number_match = re.match(r"^\d+[.)]\s+(.+)$", stripped)
        if bullet_match or number_match:
            flush_paragraph()
            text = clean_inline((bullet_match or number_match).group(1))
            p = doc.add_paragraph(text, style="List Bullet" if bullet_match else "List Number")
            p.paragraph_format.keep_together = True
            idx += 1
            continue

        if stripped.startswith(">"):
            flush_paragraph()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.right_indent = Inches(0.5)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            run = p.add_run(clean_inline(stripped.lstrip("> ")))
            set_run_font(run, size=11, italic=True, color=MUTED)
            idx += 1
            continue

        if not stripped:
            flush_paragraph()
        else:
            paragraph_buffer.append(stripped)
        idx += 1
    flush_paragraph()
    doc.add_page_break()


def load_font(size, bold=False):
    candidates = [
        Path("C:/Windows/Fonts/timesbd.ttf" if bold else "C:/Windows/Fonts/times.ttf"),
        Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def pil_color(value):
    if isinstance(value, str) and re.fullmatch(r"[0-9A-Fa-f]{6}", value):
        return f"#{value}"
    return value


def draw_arrow(draw, start, end, color=BLUE, width=4):
    color = pil_color(color)
    draw.line([start, end], fill=color, width=width)
    x1, y1 = start
    x2, y2 = end
    if abs(x2 - x1) >= abs(y2 - y1):
        direction = 1 if x2 > x1 else -1
        points = [(x2, y2), (x2 - 14 * direction, y2 - 8), (x2 - 14 * direction, y2 + 8)]
    else:
        direction = 1 if y2 > y1 else -1
        points = [(x2, y2), (x2 - 8, y2 - 14 * direction), (x2 + 8, y2 - 14 * direction)]
    draw.polygon(points, fill=color)


def draw_box(draw, xy, title, subtitle="", fill="FFFFFF"):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(
        xy,
        radius=16,
        fill=pil_color(fill),
        outline=pil_color(BLUE),
        width=3,
    )
    title_font = load_font(26, bold=True)
    body_font = load_font(20)
    bbox = draw.multiline_textbbox((0, 0), title, font=title_font, align="center", spacing=4)
    tx = (x1 + x2 - (bbox[2] - bbox[0])) / 2
    ty = y1 + 18
    draw.multiline_text(
        (tx, ty),
        title,
        font=title_font,
        fill=pil_color(INK),
        align="center",
        spacing=4,
    )
    if subtitle:
        bbox = draw.multiline_textbbox((0, 0), subtitle, font=body_font, align="center", spacing=4)
        sx = (x1 + x2 - (bbox[2] - bbox[0])) / 2
        sy = y2 - (bbox[3] - bbox[1]) - 18
        draw.multiline_text(
            (sx, sy),
            subtitle,
            font=body_font,
            fill=pil_color(MUTED),
            align="center",
            spacing=4,
        )


def new_canvas(title):
    image = Image.new("RGB", (1600, 900), pil_color("FFFFFF"))
    draw = ImageDraw.Draw(image)
    draw.text((60, 35), title, font=load_font(34, bold=True), fill=pil_color(INK))
    draw.line([(60, 90), (1540, 90)], fill=pil_color(BLUE), width=4)
    return image, draw


def generate_diagrams():
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    paths = {}

    image, draw = new_canvas("Contexto y actores de SendaDocs")
    draw_box(draw, (620, 300, 980, 600), "SendaDocs", "Gestión documental\ny operativa", LIGHT_BLUE)
    actors = [
        ((80, 180, 410, 330), "Contabilidad"),
        ((80, 570, 410, 720), "Tesorería"),
        ((1190, 180, 1520, 330), "Aprobadores"),
        ((1190, 570, 1520, 720), "Administración"),
    ]
    for box, title in actors:
        draw_box(draw, box, title)
        sx = box[2] if box[0] < 600 else box[0]
        sy = (box[1] + box[3]) // 2
        ex = 620 if box[0] < 600 else 980
        ey = 450
        draw_arrow(draw, (sx, sy), (ex, ey))
    path = ASSET_DIR / "figura_contexto.png"
    image.save(path)
    paths["context"] = path

    image, draw = new_canvas("Flujo documental principal")
    labels = [
        ("Recepción", "XML/PDF"),
        ("Validación", "sociedad y duplicados"),
        ("Contabilización", "cuentas y centros"),
        ("Trámite", "aprobaciones"),
        ("Pago", "tesorería"),
    ]
    x = 50
    for idx, (title, subtitle) in enumerate(labels):
        draw_box(draw, (x, 330, x + 250, 570), title, subtitle, LIGHT_BLUE if idx in (0, 4) else "FFFFFF")
        if idx < len(labels) - 1:
            draw_arrow(draw, (x + 250, 450), (x + 310, 450))
        x += 310
    path = ASSET_DIR / "figura_flujo.png"
    image.save(path)
    paths["flow"] = path

    image, draw = new_canvas("Modelo conceptual del dominio")
    nodes = [
        ((80, 180, 380, 340), "Sociedad", "1..N documentos"),
        ((650, 170, 950, 350), "Documento", "factura / nota / tiquete"),
        ((1220, 180, 1520, 340), "Proveedor", "emisor"),
        ((380, 590, 680, 760), "Trámite", "aprobación y pago"),
        ((920, 590, 1220, 760), "Usuario", "rol y permisos"),
    ]
    for box, title, subtitle in nodes:
        draw_box(draw, box, title, subtitle, LIGHT_BLUE if title == "Documento" else "FFFFFF")
    for start, end in [
        ((380, 260), (650, 260)),
        ((950, 260), (1220, 260)),
        ((760, 350), (550, 590)),
        ((840, 350), (1070, 590)),
        ((680, 675), (920, 675)),
    ]:
        draw_arrow(draw, start, end)
    path = ASSET_DIR / "figura_dominio.png"
    image.save(path)
    paths["domain"] = path

    image, draw = new_canvas("Arquitectura actual por capas")
    layers = [
        ("Frontend", "React + Vite"),
        ("API y rutas", "Express + autenticación"),
        ("Casos de uso", "reglas y orquestación"),
        ("Repositorios", "SQL y acceso documental"),
        ("Persistencia", "PostgreSQL + filesystem"),
    ]
    y = 135
    for idx, (title, subtitle) in enumerate(layers):
        draw_box(draw, (260, y, 1340, y + 115), title, subtitle, LIGHT_BLUE if idx % 2 == 0 else "FFFFFF")
        if idx < len(layers) - 1:
            draw_arrow(draw, (800, y + 115), (800, y + 145))
        y += 145
    path = ASSET_DIR / "figura_arquitectura_actual.png"
    image.save(path)
    paths["architecture"] = path

    image, draw = new_canvas("Despliegue actual: entorno local de desarrollo y pruebas")
    draw_box(draw, (120, 300, 480, 590), "Navegador", "interfaz React")
    draw_box(draw, (620, 300, 980, 590), "Equipo local", "Vite + Express", LIGHT_BLUE)
    draw_box(draw, (1120, 180, 1500, 390), "PostgreSQL", "base local")
    draw_box(draw, (1120, 540, 1500, 750), "Filesystem", "documentos locales")
    draw_arrow(draw, (480, 445), (620, 445))
    draw_arrow(draw, (980, 390), (1120, 285))
    draw_arrow(draw, (980, 520), (1120, 645))
    path = ASSET_DIR / "figura_despliegue_actual.png"
    image.save(path)
    paths["local"] = path

    image, draw = new_canvas("PROPUESTA FUTURA NO IMPLEMENTADA: despliegue objetivo en Azure")
    nodes = [
        ((70, 315, 330, 570), "Usuarios", "HTTPS"),
        ((430, 315, 730, 570), "Aplicación web", "frontend + API"),
        ((850, 120, 1170, 330), "PostgreSQL", "servicio administrado"),
        ((850, 540, 1170, 750), "Blob Storage", "documentos"),
        ((1280, 120, 1540, 330), "Key Vault", "secretos"),
        ((1280, 540, 1540, 750), "Monitor", "métricas y alertas"),
    ]
    for box, title, subtitle in nodes:
        draw_box(draw, box, title, subtitle, LIGHT_BLUE if title == "Aplicación web" else "FFFFFF")
    for start, end in [
        ((330, 440), (430, 440)),
        ((730, 390), (850, 225)),
        ((730, 515), (850, 645)),
        ((1170, 225), (1280, 225)),
        ((1170, 645), (1280, 645)),
    ]:
        draw_arrow(draw, start, end)
    path = ASSET_DIR / "figura_azure_objetivo.png"
    image.save(path)
    paths["azure"] = path
    return paths


def add_references(doc):
    doc.add_paragraph("Referencias", style="Heading 1")
    references = [
        (
            "Atlassian. (s. f.). Use your Scrum backlog. Atlassian Support. "
            "https://support.atlassian.com/jira-software-cloud/docs/use-your-scrum-backlog/"
        ),
        (
            "Meta Platforms, Inc. (s. f.). React reference overview. React. "
            "https://react.dev/reference/react"
        ),
        (
            "Microsoft. (s. f.). Azure Architecture Center. Microsoft Learn. "
            "https://learn.microsoft.com/azure/architecture/"
        ),
        (
            "Microsoft. (2026). What is Azure Database for PostgreSQL? Microsoft Learn. "
            "https://learn.microsoft.com/azure/postgresql/overview"
        ),
        (
            "PostgreSQL Global Development Group. (s. f.). PostgreSQL documentation. "
            "https://www.postgresql.org/docs/"
        ),
        (
            "Schwaber, K., & Sutherland, J. (2020). La Guía Scrum: La guía definitiva de "
            "Scrum. https://scrumguides.org/docs/scrumguide/v2020/"
            "2020-Scrum-Guide-Spanish-Latin-South-American.pdf"
        ),
        (
            "Equipo SendaDocs. (2026). Repositorio y documentación técnica de SendaDocs "
            "[Código fuente y documentación interna]."
        ),
    ]
    for reference in references:
        p = doc.add_paragraph(reference)
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
        p.paragraph_format.space_after = Pt(0)
    doc.add_page_break()


def add_appendices(doc):
    doc.add_paragraph("Anexos", style="Heading 1")
    doc.add_paragraph("Anexo A. Trazabilidad de los artefactos", style="Heading 2")
    rows = [["Artefacto", "Responsabilidad principal", "Incidencia"]]
    rows.extend(
        [
            ["Definición del negocio", "José Antonio Ramírez Calero", "SCRUM-3"],
            ["Plan Scrum y backlog", "José Antonio Ramírez Calero", "SCRUM-4"],
            ["Requisitos y aceptación", "José Antonio; revisión de José Sosa pendiente", "SCRUM-5"],
            ["Casos de uso y flujo", "José Antonio; revisión de José Sosa pendiente", "SCRUM-6"],
            ["Factibilidad y riesgos", "José Antonio; revisión de José Sosa pendiente", "SCRUM-9"],
            ["Modelado y arquitectura", "José Antonio; revisión de José Sosa pendiente", "SCRUM-8"],
            ["Reporte de pruebas", "José Antonio; revisión de José Sosa pendiente", "SCRUM-10"],
            ["Documento final", "José Antonio; revisión grupal pendiente", "SCRUM-12"],
        ]
    )
    add_markdown_table(doc, rows)

    doc.add_paragraph("Anexo B. Evidencia editable de diagramas", style="Heading 2")
    p = doc.add_paragraph()
    p.add_run(
        "Los diagramas editables de casos de uso, flujo, actividad, dominio, arquitectura y "
        "despliegue se conservan en el FigJam del proyecto: "
        "https://www.figma.com/board/O9JU6rvEnyOmICeRJk7g3P"
    )

    doc.add_paragraph("Anexo C. Estado de revisión", style="Heading 2")
    p = doc.add_paragraph(
        "Este documento es un borrador integrado. No debe declararse como versión final "
        "hasta incorporar la revisión por pares de José Sosa y confirmar los datos "
        "administrativos de la entrega."
    )
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def build():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    figures = generate_diagrams()
    figure_by_heading = {
        "Diagrama General De Casos De Uso": (
            figures["context"],
            "Figura 1. Contexto y actores principales de SendaDocs. Elaboración propia.",
        ),
        "DFD Nivel 1": (
            figures["flow"],
            "Figura 2. Flujo documental principal. Elaboración propia.",
        ),
        "Diagrama De Actividad Del Flujo Principal": (
            figures["flow"],
            "Figura 3. Actividad del flujo principal. Elaboración propia.",
        ),
        "Diagrama De Clases Conceptual": (
            figures["domain"],
            "Figura 4. Modelo conceptual del dominio. Elaboración propia.",
        ),
        "Arquitectura Actual": (
            figures["architecture"],
            "Figura 5. Arquitectura actual por capas. Elaboración propia.",
        ),
        "Despliegue Actual": (
            figures["local"],
            "Figura 6. Despliegue local actual. Elaboración propia.",
        ),
        "Despliegue Objetivo En Azure": (
            figures["azure"],
            "Figura 7. Despliegue objetivo en Azure, no implementado. Elaboración propia.",
        ),
    }

    doc = Document()
    configure_document(doc)
    add_title_page(doc)
    add_abstract(doc)
    add_toc(doc)

    doc.add_paragraph("Introducción", style="Heading 1")
    p = doc.add_paragraph(
        "La práctica se desarrolla sobre una aplicación existente. El objetivo no es "
        "presentar una construcción ficticia desde cero, sino convertir evidencia técnica "
        "real en un análisis académico coherente, verificable y útil para la evolución del "
        "producto. Se distingue entre estado actual, trabajo de formalización y propuestas "
        "futuras."
    )
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Inches(0.5)
    doc.add_paragraph("Método de trabajo", style="Heading 2")
    methods = [
        "Revisión del repositorio, documentación y base local.",
        "Actualización del backlog y responsables en Jira.",
        "Modelado de requisitos, procesos, arquitectura y riesgos.",
        "Validación mediante pruebas automatizadas, análisis estático y compilación.",
        "Consolidación de evidencias con separación entre estado actual y propuesta futura.",
    ]
    for item in methods:
        doc.add_paragraph(item, style="List Number")
    doc.add_page_break()

    for chapter_title, filename in SOURCE_FILES:
        add_markdown(doc, SOURCE_DIR / filename, chapter_title, figure_by_heading)

    doc.add_paragraph("Conclusiones Y Recomendaciones", style="Heading 1")
    conclusions = [
        (
            "SendaDocs cubre un problema empresarial real: la falta de continuidad y "
            "trazabilidad entre recepción, contabilización, aprobación y pago."
        ),
        (
            "El estado actual es técnicamente viable para desarrollo y pruebas, pero el "
            "despliegue productivo requiere infraestructura, respaldo, observabilidad, "
            "seguridad y pruebas de carga formalmente definidos."
        ),
        (
            "La evidencia automatizada muestra una base estable: 631 pruebas aprobadas, "
            "compilación correcta y estructura local de PostgreSQL disponible."
        ),
        (
            "La propuesta en Azure debe permanecer como objetivo futuro hasta completar "
            "costos, red, seguridad, migración y criterios de operación."
        ),
        (
            "Antes de la entrega se deben registrar las revisiones de José Sosa, actualizar "
            "los artefactos que correspondan, ejecutar una lectura final y confirmar "
            "presentación y video."
        ),
    ]
    for item in conclusions:
        doc.add_paragraph(item, style="List Number")
    doc.add_page_break()

    add_references(doc)
    add_appendices(doc)
    doc.core_properties.title = "SendaDocs - Informe técnico de Análisis de Sistemas"
    doc.core_properties.subject = "Práctica universitaria de Análisis de Sistemas"
    doc.core_properties.author = "José Antonio Ramírez Calero y José Sosa"
    doc.core_properties.keywords = "SendaDocs, análisis de sistemas, Scrum, gestión documental"
    doc.save(DOCX_PATH)
    print(DOCX_PATH)


if __name__ == "__main__":
    build()
