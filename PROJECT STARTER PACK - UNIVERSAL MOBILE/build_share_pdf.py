from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


BASE_DIR = Path(__file__).resolve().parent
INPUT_MD = BASE_DIR / "GUIA_COMPARTIBLE_INSTALACION.md"
OUTPUT_PDF = BASE_DIR / "GUIA_COMPARTIBLE_INSTALACION.pdf"


def register_fonts():
    windows_fonts = Path("C:/Windows/Fonts")
    candidates = {
        "Body": windows_fonts / "arial.ttf",
        "Body-Bold": windows_fonts / "arialbd.ttf",
        "Mono": windows_fonts / "consola.ttf",
    }
    for name, path in candidates.items():
        if path.exists():
            pdfmetrics.registerFont(TTFont(name, str(path)))
    return {
        "body": "Body" if "Body" in pdfmetrics.getRegisteredFontNames() else "Helvetica",
        "body_bold": "Body-Bold" if "Body-Bold" in pdfmetrics.getRegisteredFontNames() else "Helvetica-Bold",
        "mono": "Mono" if "Mono" in pdfmetrics.getRegisteredFontNames() else "Courier",
    }


def build_styles(fonts):
    styles = getSampleStyleSheet()
    base = ParagraphStyle(
        "Base",
        parent=styles["BodyText"],
        fontName=fonts["body"],
        fontSize=10.5,
        leading=14,
        spaceAfter=6,
        alignment=TA_LEFT,
    )
    return {
        "body": base,
        "h1": ParagraphStyle(
            "H1",
            parent=base,
            fontName=fonts["body_bold"],
            fontSize=20,
            leading=24,
            spaceBefore=6,
            spaceAfter=12,
            textColor=colors.HexColor("#14324A"),
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base,
            fontName=fonts["body_bold"],
            fontSize=14,
            leading=18,
            spaceBefore=12,
            spaceAfter=8,
            textColor=colors.HexColor("#14324A"),
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base,
            fontName=fonts["body_bold"],
            fontSize=11.5,
            leading=15,
            spaceBefore=10,
            spaceAfter=6,
            textColor=colors.HexColor("#1F4E79"),
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base,
            leftIndent=14,
            firstLineIndent=-10,
            spaceAfter=4,
        ),
        "number": ParagraphStyle(
            "Number",
            parent=base,
            leftIndent=14,
            firstLineIndent=-10,
            spaceAfter=4,
        ),
        "code": ParagraphStyle(
            "Code",
            parent=base,
            fontName=fonts["mono"],
            fontSize=8.5,
            leading=10.5,
            textColor=colors.HexColor("#111111"),
        ),
    }


def code_block(text, styles):
    paragraph = Paragraph(escape(text).replace("\n", "<br/>"), styles["code"])
    table = Table([[paragraph]], colWidths=[16.7 * cm])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F3F5F7")),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#D6DBDF")),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def split_code_chunks(text, max_lines=38):
    lines = text.splitlines()
    if len(lines) <= max_lines:
        return [text]
    chunks = []
    for index in range(0, len(lines), max_lines):
        chunk = "\n".join(lines[index:index + max_lines])
        chunks.append(chunk)
    return chunks


def paragraph(text, style):
    text = text.replace("`", "")
    return Paragraph(escape(text), style)


def parse_markdown(md_text, styles):
    story = []
    in_code = False
    code_lines = []
    for raw_line in md_text.splitlines():
        line = raw_line.rstrip()

        if line.startswith("```"):
            if in_code:
                for chunk in split_code_chunks("\n".join(code_lines)):
                    story.append(code_block(chunk, styles))
                    story.append(Spacer(1, 0.18 * cm))
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue

        if in_code:
            code_lines.append(raw_line)
            continue

        stripped = line.strip()
        if not stripped:
            story.append(Spacer(1, 0.12 * cm))
            continue

        if stripped == "---":
            story.append(Spacer(1, 0.18 * cm))
            continue

        if stripped.startswith("# "):
            story.append(paragraph(stripped[2:], styles["h1"]))
            continue
        if stripped.startswith("## "):
            story.append(paragraph(stripped[3:], styles["h2"]))
            continue
        if stripped.startswith("### "):
            story.append(paragraph(stripped[4:], styles["h3"]))
            continue

        if stripped.startswith("- "):
            story.append(paragraph(f"• {stripped[2:]}", styles["bullet"]))
            continue

        parts = stripped.split(". ", 1)
        if len(parts) == 2 and parts[0].isdigit():
            story.append(paragraph(stripped, styles["number"]))
            continue

        story.append(paragraph(stripped, styles["body"]))

    if code_lines:
        for chunk in split_code_chunks("\n".join(code_lines)):
            story.append(code_block(chunk, styles))
            story.append(Spacer(1, 0.18 * cm))

    return story


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawRightString(19.2 * cm, 1.2 * cm, f"{doc.page}")
    canvas.restoreState()


def main():
    fonts = register_fonts()
    styles = build_styles(fonts)
    story = parse_markdown(INPUT_MD.read_text(encoding="utf-8"), styles)
    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
        title="English Training Lab - Guia Compartible",
        author="OpenAI Codex",
    )
    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)


if __name__ == "__main__":
    main()
