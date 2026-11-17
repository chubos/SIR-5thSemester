#!/usr/bin/env python3
"""Folder Kandydaci dla grupy L05, zespołu 03: 18 kompletów na ocenę 5.0."""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".pydeps"))

from reportlab.lib.colors import HexColor, white, Color
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    FrameBreak,
    HRFlowable,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageTemplate,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from kandydaci_data import CANDIDATES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "Kandydaci")
PHOTO_DIR = os.path.join(ROOT, "photos")
FONT_DIR = "/System/Library/Fonts/Supplemental"
PAGE_W, PAGE_H = A4


def photo_path(person):
    name = person.get("photo")
    if not name:
        return None
    path = name if os.path.isabs(name) else os.path.join(PHOTO_DIR, name)
    return path if os.path.isfile(path) else None


def photo_flowable(person, size=78):
    path = photo_path(person)
    if not path:
        return None
    return Image(path, width=size, height=size)

FONT_FILES = {
    "Times": (
        "Times New Roman.ttf",
        "Times New Roman Bold.ttf",
        "Times New Roman Italic.ttf",
        "Times New Roman Bold Italic.ttf",
    ),
    "Arial": (
        "Arial.ttf",
        "Arial Bold.ttf",
        "Arial Italic.ttf",
        "Arial Bold Italic.ttf",
    ),
    "Georgia": (
        "Georgia.ttf",
        "Georgia Bold.ttf",
        "Georgia Italic.ttf",
        "Georgia Bold Italic.ttf",
    ),
    "Verdana": (
        "Verdana.ttf",
        "Verdana Bold.ttf",
        "Verdana Italic.ttf",
        "Verdana Bold Italic.ttf",
    ),
    "Trebuchet": (
        "Trebuchet MS.ttf",
        "Trebuchet MS Bold.ttf",
        "Trebuchet MS Italic.ttf",
        "Trebuchet MS Bold Italic.ttf",
    ),
    "Courier": (
        "Courier New.ttf",
        "Courier New Bold.ttf",
        "Courier New Italic.ttf",
        "Courier New Bold Italic.ttf",
    ),
}


def register_fonts():
    for family, files in FONT_FILES.items():
        regular, bold, italic, bolditalic = files
        pdfmetrics.registerFont(TTFont(family, os.path.join(FONT_DIR, regular)))
        pdfmetrics.registerFont(TTFont(family + "-Bold", os.path.join(FONT_DIR, bold)))
        pdfmetrics.registerFont(TTFont(family + "-Italic", os.path.join(FONT_DIR, italic)))
        pdfmetrics.registerFont(TTFont(family + "-BoldItalic", os.path.join(FONT_DIR, bolditalic)))
        registerFontFamily(
            family,
            normal=family,
            bold=family + "-Bold",
            italic=family + "-Italic",
            boldItalic=family + "-BoldItalic",
        )


def esc(text):
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def hex_color(value):
    return value if isinstance(value, Color) else HexColor(value)


THEMES = [
    dict(font="Times", accent="#1e3a5f", layout="classic", align="justify", heading="upper",
         bullet="•", rule=True, label="CV", body=11, name=22, ml=54, mr=54, mt=48, mb=42,
         skills="table"),
    dict(font="Arial", accent="#0f4c4c", layout="band", align="justify", heading="title",
         bullet="•", rule=False, label=None, body=10.5, name=20, ml=36, mr=36, mt=32, mb=40,
         skills="bars"),
    dict(font="Verdana", accent="#166534", layout="compact", align="left", heading="upper",
         bullet="·", rule=False, label=None, body=9, name=18, ml=28, mr=24, mt=26, mb=32,
         skills="bullets"),
    dict(font="Georgia", accent="#7f1d1d", layout="euro", align="justify", heading="upper",
         bullet="–", rule=True, label=None, body=10.5, name=20, ml=46, mr=46, mt=40, mb=40,
         skills="table"),
    dict(font="Trebuchet", accent="#9a3412", layout="blocks", align="justify", heading="title",
         bullet="•", rule=False, label=None, body=10.5, name=22, ml=40, mr=40, mt=36, mb=36,
         skills="prose"),
    dict(font="Courier", accent="#1f2937", layout="techdraw", align="left", heading="upper",
         bullet="-", rule=True, label=None, body=9, name=16, ml=40, mr=40, mt=46, mb=86,
         skills="bullets"),
    dict(font="Times", accent="#111827", layout="academic", align="justify", heading="number",
         bullet="–", rule=True, label="Curriculum vitae", body=11, name=18, ml=58, mr=58, mt=50, mb=46,
         skills="prose"),
    dict(font="Arial", accent="#312e81", layout="boxed", align="justify", heading="upper",
         bullet="•", rule=True, label="CV", body=10.5, name=20, ml=46, mr=46, mt=46, mb=46,
         skills="table"),
    dict(font="Georgia", accent="#14532d", layout="minimal", align="justify", heading="title",
         bullet="•", rule=False, label=None, body=11, name=24, ml=64, mr=64, mt=56, mb=48,
         skills="bars"),
    dict(font="Trebuchet", accent="#3f3f46", layout="classic", align="left", heading="title",
         bullet="–", rule=True, label=None, body=10.5, name=20, ml=50, mr=46, mt=44, mb=40,
         skills="bullets"),
    dict(font="Verdana", accent="#9f1239", layout="band", align="justify", heading="upper",
         bullet="•", rule=False, label=None, body=10, name=18, ml=34, mr=34, mt=30, mb=38,
         skills="table"),
    dict(font="Arial", accent="#1e3a5f", layout="sidebar", align="justify", heading="upper",
         bullet="•", rule=False, label=None, body=10, name=16, ml=36, mr=32, mt=36, mb=36,
         skills="bars"),
    dict(font="Georgia", accent="#4c1d95", layout="academic", align="justify", heading="number",
         bullet="•", rule=True, label="Curriculum vitae", body=11, name=18, ml=56, mr=56, mt=50, mb=46,
         skills="prose"),
    dict(font="Times", accent="#1e40af", layout="euro", align="justify", heading="upper",
         bullet="–", rule=True, label=None, body=10.5, name=20, ml=46, mr=46, mt=40, mb=40,
         skills="table"),
    dict(font="Arial", accent="#0f172a", layout="minimal", align="left", heading="title",
         bullet="·", rule=False, label=None, body=11, name=26, ml=60, mr=56, mt=52, mb=46,
         skills="bullets"),
    dict(font="Verdana", accent="#334155", layout="techdraw", align="left", heading="upper",
         bullet="•", rule=True, label=None, body=9.5, name=16, ml=40, mr=40, mt=46, mb=86,
         skills="bullets"),
    dict(font="Arial", accent="#155e75", layout="blocks", align="justify", heading="title",
         bullet="•", rule=False, label="Portfolio", body=10.5, name=22, ml=38, mr=38, mt=34, mb=36,
         skills="bars"),
    dict(font="Times", accent="#3f6212", layout="boxed", align="justify", heading="upper",
         bullet="–", rule=True, label="Życiorys", body=11, name=20, ml=48, mr=48, mt=48, mb=48,
         skills="prose"),
]


def make_styles(theme, font=None, forced_align=None):
    font = font or theme["font"]
    accent = hex_color(theme["accent"])
    dark = HexColor("#1f2933")
    muted = HexColor("#4b5563")
    body = theme["body"]
    align = forced_align or (TA_JUSTIFY if theme["align"] == "justify" else TA_LEFT)
    leading = body + 3.6

    def ps(name, **kw):
        defaults = dict(fontName=font, textColor=dark, alignment=align)
        defaults.update(kw)
        return ParagraphStyle(name, **defaults)

    return {
        "body": ps("body", fontSize=body, leading=leading, spaceAfter=8),
        "body_indent": ps(
            "body_indent", fontSize=body, leading=leading, firstLineIndent=16, spaceAfter=2,
        ),
        "bullet_body": ps(
            "bullet", fontSize=body, leading=leading, leftIndent=12, spaceAfter=2, alignment=TA_LEFT,
        ),
        "h2": ps(
            "h2", fontName=font + "-Bold", fontSize=body + 1.5, leading=body + 5,
            textColor=accent, spaceBefore=8, spaceAfter=2, alignment=TA_LEFT,
        ),
        "h_on": ps(
            "h_on", fontName=font + "-Bold", fontSize=body + 0.5, leading=body + 4,
            textColor=white, alignment=TA_LEFT,
        ),
        "h3": ps(
            "h3", fontName=font + "-Bold", fontSize=body, leading=body + 3,
            textColor=dark, spaceBefore=2, spaceAfter=1, alignment=TA_LEFT,
        ),
        "meta": ps(
            "meta", fontName=font + "-Italic", fontSize=body - 1, leading=body + 2,
            textColor=muted, spaceAfter=3, alignment=TA_LEFT,
        ),
        "name": ps(
            "name", fontName=font + "-Bold", fontSize=theme["name"], leading=theme["name"] + 2,
            textColor=accent, alignment=TA_LEFT, spaceAfter=1,
        ),
        "name_center": ps(
            "name_center", fontName=font + "-Bold", fontSize=theme["name"], leading=theme["name"] + 2,
            textColor=accent, alignment=TA_CENTER, spaceAfter=1,
        ),
        "name_white": ps(
            "name_white", fontName=font + "-Bold", fontSize=theme["name"], leading=theme["name"] + 2,
            textColor=white, alignment=TA_LEFT, spaceAfter=0,
        ),
        "role": ps(
            "role", fontName=font, fontSize=body + 0.5, leading=body + 4,
            textColor=dark, spaceAfter=2, alignment=TA_LEFT,
        ),
        "role_white": ps(
            "role_white", fontName=font, fontSize=body, leading=body + 3,
            textColor=HexColor("#f8fafc"), alignment=TA_LEFT, spaceAfter=0,
        ),
        "contact": ps(
            "contact", fontName=font, fontSize=body - 1, leading=body + 2,
            textColor=muted, spaceAfter=2, alignment=TA_LEFT,
        ),
        "contact_white": ps(
            "contact_white", fontName=font, fontSize=8.5, leading=11,
            textColor=HexColor("#e2e8f0"), alignment=TA_LEFT,
        ),
        "kicker": ps(
            "kicker", fontName=font, fontSize=8.5, leading=11,
            textColor=accent, alignment=TA_LEFT, spaceAfter=2,
        ),
        "kicker_center": ps(
            "kicker_center", fontName=font, fontSize=8.5, leading=11,
            textColor=accent, alignment=TA_CENTER, spaceAfter=2,
        ),
        "headline": ps(
            "headline", fontName=font + "-Italic", fontSize=body, leading=body + 3,
            textColor=muted, spaceAfter=4, alignment=TA_LEFT,
        ),
        "left": ps("left", fontSize=body, leading=leading, alignment=TA_LEFT, spaceAfter=1),
        "left_bold": ps(
            "left_bold", fontName=font + "-Bold", fontSize=body, leading=leading,
            alignment=TA_LEFT, spaceAfter=2,
        ),
        "right": ps(
            "right", fontSize=body - 0.5, leading=body + 2, alignment=TA_RIGHT, spaceAfter=1,
        ),
        "right_bold": ps(
            "right_bold", fontName=font + "-Bold", fontSize=body + 1, leading=body + 4,
            alignment=TA_RIGHT, spaceAfter=1,
        ),
        "small": ps("small", fontSize=9, leading=12, alignment=TA_LEFT, spaceAfter=1),
        "small_white": ps(
            "small_white", fontName=font, fontSize=8.5, leading=11,
            textColor=white, alignment=TA_LEFT, spaceAfter=2,
        ),
        "side_name": ps(
            "side_name", fontName=font + "-Bold", fontSize=15, leading=18,
            textColor=white, alignment=TA_LEFT, spaceAfter=3,
        ),
        "footer": ps("footer", fontSize=8, leading=10, textColor=muted, alignment=TA_LEFT),
        "skill_l": ps("skill_l", fontSize=body - 0.5, leading=body + 2, alignment=TA_LEFT),
        "skill_r": ps(
            "skill_r", fontName=font + "-Bold", fontSize=body - 0.5, leading=body + 2,
            alignment=TA_RIGHT, textColor=accent,
        ),
        "label": ps(
            "label", fontName=font + "-Bold", fontSize=8.5, leading=11,
            textColor=accent, alignment=TA_LEFT,
        ),
        "value": ps("value", fontSize=9.5, leading=12, alignment=TA_LEFT),
    }


def paras(text, style):
    out = []
    for block in str(text).split("\n\n"):
        block = block.strip()
        if block:
            out.append(Paragraph(esc(block).replace("\n", "<br/>"), style))
    return out


def decorate(canvas, doc, theme, person, kind):
    layout = theme["layout"]
    accent = hex_color(theme["accent"])
    canvas.saveState()
    if kind != "CV":
        canvas.setFillColor(accent)
        canvas.rect(0, PAGE_H - 10, PAGE_W, 10, fill=1, stroke=0)
        canvas.rect(0, 0, PAGE_W, 8, fill=1, stroke=0)
    elif layout == "classic":
        canvas.setStrokeColor(accent)
        canvas.setLineWidth(2.2)
        y = PAGE_H - 32
        canvas.line(theme["ml"], y, PAGE_W - theme["mr"], y)
        canvas.setLineWidth(0.4)
        canvas.line(theme["ml"], y - 4, PAGE_W - theme["mr"], y - 4)
    elif layout == "techdraw":
        canvas.setStrokeColor(accent)
        canvas.setLineWidth(1.3)
        canvas.rect(16, 16, PAGE_W - 32, PAGE_H - 32, fill=0, stroke=1)
        canvas.setLineWidth(0.4)
        canvas.rect(22, 22, PAGE_W - 44, PAGE_H - 44, fill=0, stroke=1)
        canvas.line(22, 72, PAGE_W - 22, 72)
        canvas.line(PAGE_W - 230, 22, PAGE_W - 230, 72)
        canvas.line(PAGE_W - 120, 22, PAGE_W - 120, 72)
        canvas.setFillColor(accent)
        canvas.setFont(theme["font"], 8)
        canvas.drawString(30, 52, "DOKUMENT")
        canvas.drawString(30, 38, "CV  " + person["nn"])
        canvas.drawString(PAGE_W - 220, 52, "ARKUSZ")
        canvas.drawString(PAGE_W - 220, 38, str(canvas.getPageNumber()))
        canvas.drawString(PAGE_W - 110, 52, "FORMAT")
        canvas.drawString(PAGE_W - 110, 38, "A4")
    elif layout == "minimal":
        canvas.setFillColor(accent)
        canvas.rect(0, PAGE_H - 8, PAGE_W, 8, fill=1, stroke=0)
    elif layout == "boxed":
        canvas.setStrokeColor(accent)
        canvas.setLineWidth(3)
        canvas.rect(18, 18, PAGE_W - 36, PAGE_H - 36, fill=0, stroke=1)
    elif layout == "compact":
        canvas.setFillColor(accent)
        canvas.rect(0, 0, 8, PAGE_H, fill=1, stroke=0)
    elif layout == "blocks":
        canvas.setFillColor(accent)
        canvas.rect(0, PAGE_H - 12, PAGE_W, 12, fill=1, stroke=0)
        canvas.rect(0, 0, PAGE_W, 8, fill=1, stroke=0)
    elif layout == "academic":
        canvas.setStrokeColor(accent)
        canvas.setLineWidth(0.6)
        canvas.line(theme["ml"], 34, PAGE_W - theme["mr"], 34)
        canvas.setFillColor(HexColor("#444444"))
        canvas.setFont(theme["font"] + "-Italic", 8)
        canvas.drawRightString(
            PAGE_W - theme["mr"], 20,
            person["name"] + "   ·   " + str(canvas.getPageNumber()),
        )
    elif layout == "euro":
        canvas.setFillColor(accent)
        canvas.rect(0, PAGE_H - 7, PAGE_W, 7, fill=1, stroke=0)
    elif layout == "band":
        canvas.setFillColor(accent)
        canvas.rect(0, 0, PAGE_W, 8, fill=1, stroke=0)
    if layout not in ("techdraw", "academic", "boxed") and kind == "CV":
        canvas.setFillColor(HexColor("#6b7280"))
        canvas.setFont(theme["font"], 8)
        canvas.drawCentredString(PAGE_W / 2, 18, str(canvas.getPageNumber()))
    canvas.restoreState()


def heading(text, theme, styles, width, index):
    label = text
    if theme["heading"] == "upper":
        label = text.upper()
    elif theme["heading"] == "number":
        label = f"{index}.  {text}"
    if theme["layout"] in ("blocks", "compact", "band"):
        table = Table([[Paragraph(esc(label), styles["h_on"])]], colWidths=[width])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), hex_color(theme["accent"])),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
        ]))
        return [Spacer(1, 8), table, Spacer(1, 6)]
    out = [Paragraph(esc(label), styles["h2"])]
    if theme.get("rule", True):
        out.append(HRFlowable(
            width="100%", thickness=1, color=hex_color(theme["accent"]), spaceBefore=0, spaceAfter=6,
        ))
    return out


def skill_flowables(person, theme, styles, width):
    mode = theme["skills"]
    if mode == "prose":
        return paras(person["skills_prose"], styles["body"])
    if mode == "bullets":
        out = []
        for name, level in person["skills"]:
            out.append(Paragraph(
                esc(theme["bullet"] + "  " + name + " — " + level),
                styles["bullet_body"],
            ))
        return out
    if mode == "bars":
        rows = []
        for name, level in person["skills"]:
            match = re.match(r"(\d)\s*/\s*5", level)
            if match:
                n = int(match.group(1))
                graphic = "#" * n + "-" * (5 - n)
                right = graphic + "  " + level
            else:
                right = level
            rows.append([
                Paragraph(esc(name), styles["skill_l"]),
                Paragraph(esc(right), styles["skill_r"]),
            ])
        table = Table(rows, colWidths=[width * 0.62, width * 0.38])
        table.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 2),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ("LINEBELOW", (0, 0), (-1, -2), 0.2, HexColor("#e5e7eb")),
        ]))
        return [table]
    rows = []
    for name, level in person["skills"]:
        rows.append([
            Paragraph(esc(name), styles["skill_l"]),
            Paragraph(esc(level), styles["skill_r"]),
        ])
    table = Table(rows, colWidths=[width * 0.72, width * 0.28])
    bg = [white, HexColor("#f8fafc")]
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#f8fafc")),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), bg),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, -1), 0.2, HexColor("#e5e7eb")),
    ]))
    return [table]


def jobs_flowables(person, theme, styles):
    out = []
    for job in person["jobs"]:
        block = [
            Paragraph(f"<b>{esc(job['title'])}</b>, {esc(job['org'])}", styles["h3"]),
            Paragraph(esc(job["when"] + "   ·   " + job["place"]), styles["meta"]),
        ]
        for point in job["points"]:
            block.append(Paragraph(
                esc(theme["bullet"] + "  " + point), styles["bullet_body"],
            ))
        block.append(Spacer(1, 4))
        out.append(KeepTogether(block))
    return out


def edu_flowables(person, theme, styles):
    out = []
    for edu in person["education"]:
        block = [
            Paragraph(f"<b>{esc(edu['title'])}</b>", styles["h3"]),
            Paragraph(esc(edu["org"]), styles["body"]),
            Paragraph(esc(edu["when"]), styles["meta"]),
        ]
        out.append(KeepTogether(block))
    return out


def projects_flowables(person, theme, styles):
    out = []
    for project in person["projects"]:
        block = [
            Paragraph(f"<b>{esc(project['title'])}</b>", styles["h3"]),
            Paragraph(esc(project["when"]), styles["meta"]),
        ]
        for point in project["points"]:
            block.append(Paragraph(
                esc(theme["bullet"] + "  " + point), styles["bullet_body"],
            ))
        block.append(Spacer(1, 4))
        out.append(KeepTogether(block))
    return out


def extra_flowables(person, styles, theme):
    out = []
    for line in person["extra"]:
        out.append(Paragraph(esc(theme["bullet"] + "  " + line), styles["bullet_body"]))
    return out


SECTION_TITLES = {
    "profile": "Profil",
    "jobs": "Doświadczenie zawodowe",
    "education": "Wykształcenie",
    "skills": "Umiejętności",
    "projects": "Projekty inżynierskie",
    "extra": "Dyspozycyjność i warunki",
}


def section_flow(key, person, theme, styles, width, index):
    custom = person.get("section_titles", {})
    title = custom.get(key, SECTION_TITLES[key])
    head = heading(title, theme, styles, width, index)
    if key == "profile":
        body = paras(person["profile"], styles["body"])
    elif key == "jobs":
        body = jobs_flowables(person, theme, styles)
    elif key == "education":
        body = edu_flowables(person, theme, styles)
    elif key == "skills":
        body = skill_flowables(person, theme, styles, width)
    elif key == "projects":
        body = projects_flowables(person, theme, styles)
    else:
        body = extra_flowables(person, styles, theme)
    return head + body


def _text_header_blocks(person, theme, styles, centered=False):
    blocks = []
    if theme.get("label"):
        blocks.append(Paragraph(
            esc(theme["label"]),
            styles["kicker_center"] if centered else styles["kicker"],
        ))
    blocks.append(Paragraph(
        esc(person["name"]),
        styles["name_center"] if centered else styles["name"],
    ))
    role_style = styles["role"]
    contact_style = styles["contact"]
    headline_style = styles["headline"]
    if centered:
        role_style = ParagraphStyle("role_c", parent=styles["role"], alignment=TA_CENTER)
        contact_style = ParagraphStyle("contact_c", parent=styles["contact"], alignment=TA_CENTER)
        headline_style = ParagraphStyle("headline_c", parent=styles["headline"], alignment=TA_CENTER)
    blocks.append(Paragraph(esc(person["role"]), role_style))
    if person.get("headline"):
        blocks.append(Paragraph(esc(person["headline"]), headline_style))
    blocks.append(Paragraph(
        esc(person["city"] + "   ·   " + person["email"] + "   ·   " + person["phone_main"]),
        contact_style,
    ))
    return blocks


def header_flow(person, theme, styles, width):
    photo = photo_flowable(person, size=82 if theme["layout"] != "euro" else 76)
    if theme["layout"] == "band":
        left = [
            Paragraph(esc(person["name"]), styles["name_white"]),
            Paragraph(esc(person["role"]), styles["role_white"]),
            Paragraph(
                esc(person["city"] + "   ·   " + person["email"] + "   ·   " + person["phone_main"]),
                styles["contact_white"],
            ),
        ]
        if photo:
            data = [[left, photo]]
            table = Table(data, colWidths=[width - 96, 90])
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), hex_color(theme["accent"])),
                ("LEFTPADDING", (0, 0), (0, 0), 12),
                ("RIGHTPADDING", (0, 0), (0, 0), 6),
                ("LEFTPADDING", (1, 0), (1, 0), 4),
                ("RIGHTPADDING", (1, 0), (1, 0), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
            ]))
        else:
            table = Table([[x] for x in left], colWidths=[width])
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), hex_color(theme["accent"])),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (0, 0), 12),
                ("BOTTOMPADDING", (0, -1), (-1, -1), 10),
                ("TOPPADDING", (0, 1), (-1, -1), 1),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]))
        out = [table, Spacer(1, 10)]
        if person.get("headline"):
            out.append(Paragraph(esc(person["headline"]), styles["headline"]))
        return out
    if theme["layout"] == "euro":
        info = []
        if theme.get("label"):
            info.append(Paragraph(esc(theme["label"]), styles["kicker"]))
        info.append(Paragraph(esc(person["name"]), styles["name"]))
        info.append(Paragraph(esc(person["role"]), styles["role"]))
        info.append(Spacer(1, 6))
        rows = [
            [Paragraph("Miasto", styles["label"]), Paragraph(esc(person["city"]), styles["value"])],
            [Paragraph("E-mail", styles["label"]), Paragraph(esc(person["email"]), styles["value"])],
            [Paragraph("Telefon", styles["label"]), Paragraph(esc(person["phone_main"]), styles["value"])],
            [Paragraph("Rola", styles["label"]), Paragraph(esc(person["role"]), styles["value"])],
        ]
        meta = Table(rows, colWidths=[width * 0.22 if not photo else (width - 96) * 0.24,
                                     width * 0.78 if not photo else (width - 96) * 0.76])
        meta.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), HexColor("#f8fafc")),
            ("BOX", (0, 0), (-1, -1), 0.4, hex_color(theme["accent"])),
            ("LINEBELOW", (0, 0), (-1, -2), 0.2, HexColor("#e5e7eb")),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))
        info.append(meta)
        if photo:
            wrap = Table([[info, photo]], colWidths=[width - 96, 90])
            wrap.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
            ]))
            return [wrap, Spacer(1, 8)]
        info.append(Spacer(1, 8))
        return info
    centered = theme["layout"] == "classic" and theme["font"] == "Times" and theme["heading"] == "upper"
    blocks = _text_header_blocks(person, theme, styles, centered=centered)
    if photo and not centered:
        text_col = blocks
        wrap = Table([[text_col, photo]], colWidths=[width - 96, 90])
        wrap.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("ALIGN", (1, 0), (1, 0), "RIGHT"),
            ("TOPPADDING", (1, 0), (1, 0), 2),
        ]))
        return [wrap, Spacer(1, 6)]
    if photo and centered:
        return [photo, Spacer(1, 6)] + blocks + [Spacer(1, 6)]
    return blocks + [Spacer(1, 6)]


def cv_story(person, theme, styles, width):
    story = header_flow(person, theme, styles, width)
    index = 1
    for key in person["order"]:
        story.extend(section_flow(key, person, theme, styles, width, index))
        index += 1
    return story


def build_simple(path, story, theme, person, kind):
    doc = SimpleDocTemplate(
        path,
        pagesize=A4,
        leftMargin=theme["ml"],
        rightMargin=theme["mr"],
        topMargin=theme["mt"],
        bottomMargin=theme["mb"],
        title=os.path.splitext(os.path.basename(path))[0],
        author=person["name"] if kind != "OP" else person.get("_author", person["name"]),
    )
    doc.build(
        story,
        onFirstPage=lambda c, d: decorate(c, d, theme, person, kind),
        onLaterPages=lambda c, d: decorate(c, d, theme, person, kind),
    )


def build_sidebar(path, person, theme):
    styles = make_styles(theme)
    side = make_styles(theme)
    accent = hex_color(theme["accent"])
    left_w = 168
    right_w = PAGE_W - left_w - 28

    def draw(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(accent)
        canvas.rect(0, 0, left_w, PAGE_H, fill=1, stroke=0)
        canvas.setFillColor(HexColor("#6b7280"))
        canvas.setFont(theme["font"], 8)
        canvas.drawCentredString(left_w + (PAGE_W - left_w) / 2, 16, str(canvas.getPageNumber()))
        canvas.restoreState()

    doc = BaseDocTemplate(
        path,
        pagesize=A4,
        title=os.path.splitext(os.path.basename(path))[0],
        author=person["name"],
    )
    frame_l = Frame(
        0, 0, left_w, PAGE_H, id="L",
        leftPadding=14, rightPadding=12, topPadding=22, bottomPadding=18,
    )
    frame_r = Frame(
        left_w, 28, PAGE_W - left_w - 18, PAGE_H - 46, id="R",
        leftPadding=12, rightPadding=12, topPadding=8, bottomPadding=8,
    )
    frame_later = Frame(
        left_w, 28, PAGE_W - left_w - 18, PAGE_H - 46, id="R2",
        leftPadding=12, rightPadding=12, topPadding=8, bottomPadding=8,
    )
    doc.addPageTemplates([
        PageTemplate(id="First", frames=[frame_l, frame_r], onPage=draw),
        PageTemplate(id="Later", frames=[frame_later], onPage=draw),
    ])
    left = []
    side_photo = photo_flowable(person, size=112)
    if side_photo:
        left.extend([side_photo, Spacer(1, 10)])
    left.extend([
        Paragraph(esc(person["name"]), side["side_name"]),
        Paragraph(esc(person["role"]), side["small_white"]),
        Spacer(1, 8),
        Paragraph(esc(person["city"]), side["small_white"]),
        Paragraph(esc(person["email"]), side["small_white"]),
        Paragraph(esc(person["phone_main"]), side["small_white"]),
        Spacer(1, 10),
    ])
    for line in person.get("sidebar", []):
        left.append(Paragraph(esc(line), side["small_white"]))
    right = []
    styles_right = styles
    index = 1
    for key in person["order"]:
        right.extend(section_flow(key, person, theme, styles_right, right_w - 24, index))
        index += 1
    doc.build([NextPageTemplate("Later")] + left + [FrameBreak()] + right)


def build_cv(person, theme, path):
    if theme["layout"] == "sidebar":
        build_sidebar(path, person, theme)
        return
    styles = make_styles(theme)
    width = PAGE_W - theme["ml"] - theme["mr"]
    build_simple(path, cv_story(person, theme, styles, width), theme, person, "CV")


def letter_story(person, theme, styles, width, layout):
    story = []
    if layout == "formal":
        story.append(Paragraph(esc(person["name"]), styles["right_bold"]))
        story.append(Paragraph(esc(person["role"]), styles["right"]))
        story.append(Paragraph(
            esc(person["city"] + "  ·  " + person["email"] + "  ·  " + person["phone_main"]),
            styles["right"],
        ))
        story.append(Spacer(1, 8))
        story.append(Paragraph(esc(person["lm_place_date"]), styles["right"]))
        story.append(Spacer(1, 12))
        for line in person["lm_recipient"].split("\n"):
            story.append(Paragraph(esc(line), styles["left"]))
        story.append(Spacer(1, 10))
        story.append(Paragraph(esc(person["lm_subject"]), styles["left_bold"]))
        story.append(Spacer(1, 8))
        story.extend(paras(person["lm"], styles["body"]))
    elif layout == "email":
        rows = [
            [Paragraph("<b>Od</b>", styles["label"]), Paragraph(esc(person["name"] + "  <" + person["email"] + ">"), styles["small"])],
            [Paragraph("<b>Do</b>", styles["label"]), Paragraph(esc("Zespół projektowy platformy autonomicznej"), styles["small"])],
            [Paragraph("<b>Data</b>", styles["label"]), Paragraph(esc(person["lm_place_date"]), styles["small"])],
            [Paragraph("<b>Temat</b>", styles["label"]), Paragraph(esc(person["lm_subject"]), styles["small"])],
        ]
        table = Table(rows, colWidths=[width * 0.16, width * 0.84])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), HexColor("#f8fafc")),
            ("BOX", (0, 0), (-1, -1), 0.6, hex_color(theme["accent"])),
            ("LINEBELOW", (0, 0), (-1, -2), 0.2, HexColor("#e5e7eb")),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ]))
        story.append(table)
        story.append(Spacer(1, 12))
        story.extend(paras(person["lm"], styles["body"]))
    elif layout == "indent":
        story.append(Paragraph(esc(person["lm_place_date"]), styles["right"]))
        story.append(Spacer(1, 10))
        story.append(Paragraph(esc(person["name"]), styles["left_bold"]))
        story.append(Paragraph(esc(person["lm_subject"]), styles["left"]))
        story.append(Spacer(1, 8))
        story.extend(paras(person["lm"], styles["body_indent"]))
    elif layout == "modern":
        banner = Table(
            [[Paragraph(esc(person["lm_subject"]), styles["h_on"])]],
            colWidths=[width],
        )
        banner.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), hex_color(theme["accent"])),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(banner)
        story.append(Spacer(1, 8))
        story.append(Paragraph(
            esc(person["name"] + "  ·  " + person["city"] + "  ·  " + person["lm_place_date"]),
            styles["meta"],
        ))
        story.append(Spacer(1, 6))
        story.extend(paras(person["lm"], styles["body"]))
    else:
        story.append(Paragraph(esc(person["name"]), styles["name"]))
        story.append(Paragraph(esc(person["lm_place_date"]), styles["meta"]))
        story.append(Spacer(1, 6))
        story.extend(paras(person["lm"], styles["body"]))
        story.append(Spacer(1, 6))
        story.append(Paragraph(esc(person["email"] + "  ·  " + person["phone_main"]), styles["contact"]))
    return story


LM_LAYOUTS = ["formal", "email", "indent", "modern", "simple"]


def build_lm(person, theme, path):
    layout = LM_LAYOUTS[int(person["nn"]) % 5]
    styles = make_styles(theme)
    width = PAGE_W - theme["ml"] - theme["mr"]
    # List ma ten sam krój co CV tej osoby, ale luźniejszy margines przy rysunku technicznym.
    letter_theme = dict(theme)
    if theme["layout"] == "techdraw":
        letter_theme["ml"] = 48
        letter_theme["mr"] = 48
        letter_theme["mt"] = 42
        letter_theme["mb"] = 42
        width = PAGE_W - letter_theme["ml"] - letter_theme["mr"]
    build_simple(path, letter_story(person, letter_theme, styles, width, layout), letter_theme, person, "LM")


OP_LAYOUTS = ["formal", "email", "indent", "modern", "simple", "note"]
OP_FONTS = ["Times", "Arial", "Georgia", "Verdana", "Trebuchet", "Courier"]


def opinion_story(person, opinion, styles, width, layout, accent):
    story = []
    if layout == "formal":
        story.append(Paragraph(esc(opinion["author"]), styles["right_bold"]))
        story.append(Paragraph(esc(opinion["author_role"]), styles["right"]))
        story.append(Paragraph(esc(opinion["date"]), styles["right"]))
        story.append(Spacer(1, 10))
        story.append(Paragraph("Zespół projektowy platformy autonomicznej", styles["left"]))
        story.append(Spacer(1, 8))
        story.append(Paragraph(esc(opinion["subject"]), styles["left_bold"]))
        story.append(Spacer(1, 8))
        story.extend(paras(opinion["body"], styles["body"]))
    elif layout == "email":
        rows = [
            [Paragraph("<b>Od</b>", styles["label"]), Paragraph(esc(opinion["author"]), styles["small"])],
            [Paragraph("<b>Rola</b>", styles["label"]), Paragraph(esc(opinion["author_role"]), styles["small"])],
            [Paragraph("<b>Data</b>", styles["label"]), Paragraph(esc(opinion["date"]), styles["small"])],
            [Paragraph("<b>Temat</b>", styles["label"]), Paragraph(esc(opinion["subject"]), styles["small"])],
        ]
        table = Table(rows, colWidths=[width * 0.18, width * 0.82])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), HexColor("#f8fafc")),
            ("BOX", (0, 0), (-1, -1), 0.6, accent),
            ("LINEBELOW", (0, 0), (-1, -2), 0.2, HexColor("#e5e7eb")),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ]))
        story.append(table)
        story.append(Spacer(1, 10))
        story.extend(paras(opinion["body"], styles["body"]))
    elif layout == "indent":
        story.append(Paragraph(esc(opinion["date"]), styles["right"]))
        story.append(Spacer(1, 8))
        story.append(Paragraph(esc(opinion["subject"]), styles["left_bold"]))
        story.append(Spacer(1, 6))
        story.extend(paras(opinion["body"], styles["body_indent"]))
        story.append(Spacer(1, 8))
        story.append(Paragraph(esc(opinion["author"]), styles["left_bold"]))
        story.append(Paragraph(esc(opinion["author_role"]), styles["meta"]))
    elif layout == "modern":
        banner = Table([[Paragraph(esc(opinion["subject"]), styles["h_on"])]], colWidths=[width])
        banner.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), accent),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(banner)
        story.append(Paragraph(
            esc(opinion["author"] + "  ·  " + opinion["date"]),
            styles["meta"],
        ))
        story.append(Paragraph(esc(opinion["author_role"]), styles["meta"]))
        story.append(Spacer(1, 6))
        story.extend(paras(opinion["body"], styles["body"]))
    elif layout == "note":
        story.append(Paragraph("NOTATKA SŁUŻBOWA", styles["kicker"]))
        story.append(Paragraph(esc(opinion["subject"]), styles["h3"]))
        story.append(Paragraph(
            esc("Sporządzający: " + opinion["author"] + "  ·  " + opinion["date"]),
            styles["meta"],
        ))
        story.append(Paragraph(esc(opinion["author_role"]), styles["meta"]))
        story.append(Spacer(1, 6))
        story.extend(paras(opinion["body"], styles["body"]))
    else:
        story.append(Paragraph(esc(opinion["subject"]), styles["name"]))
        story.append(Paragraph(esc(opinion["date"]), styles["meta"]))
        story.append(Spacer(1, 4))
        story.extend(paras(opinion["body"], styles["body"]))
        story.append(Spacer(1, 8))
        story.append(HRFlowable(width="40%", thickness=0.4, color=accent, spaceBefore=2, spaceAfter=4))
        story.append(Paragraph(esc(opinion["author"]), styles["left_bold"]))
        story.append(Paragraph(esc(opinion["author_role"]), styles["meta"]))
    return story


def build_opinion(person, opinion, theme, path, index):
    layout = OP_LAYOUTS[(int(person["nn"]) + index) % len(OP_LAYOUTS)]
    font = OP_FONTS[(int(person["nn"]) * 2 + index) % len(OP_FONTS)]
    op_theme = dict(theme)
    op_theme["font"] = font
    op_theme["ml"] = 50
    op_theme["mr"] = 50
    op_theme["mt"] = 46
    op_theme["mb"] = 42
    op_theme["body"] = 11
    op_theme["name"] = 16
    op_theme["align"] = "justify" if font != "Courier" else "left"
    styles = make_styles(op_theme)
    width = PAGE_W - op_theme["ml"] - op_theme["mr"]
    ghost = dict(person)
    ghost["_author"] = opinion["author"]
    ghost["name"] = opinion["author"]
    build_simple(
        path,
        opinion_story(person, opinion, styles, width, layout, hex_color(theme["accent"])),
        op_theme,
        ghost,
        "OP",
    )


def walk_strings(obj, skip_keys=()):
    found = []

    def rec(node, key=None):
        if key in skip_keys:
            return
        if isinstance(node, str):
            found.append(node)
        elif isinstance(node, dict):
            for k, v in node.items():
                if k in ("checks", "order", "theme_index", "section_titles", "kind"):
                    continue
                rec(v, k)
        elif isinstance(node, (list, tuple)):
            for item in node:
                rec(item)

    rec(obj)
    return "\n".join(found)


def cv_blob(person):
    data = {k: v for k, v in person.items() if k not in ("lm", "opinions", "checks", "lm_place_date", "lm_recipient", "lm_subject")}
    return walk_strings(data)


def opinion_blob(person):
    return walk_strings(person["opinions"])


def full_blob(person):
    return walk_strings(person)


def validate(person):
    errors = []
    checks = person["checks"]
    blob = full_blob(person)
    cv = cv_blob(person)
    opinions = opinion_blob(person)
    if checks["cv_claim"] not in cv:
        errors.append("brak tezy CV: " + checks["cv_claim"])
    if checks["denial"] not in opinions:
        errors.append("brak zaprzeczenia w opinii: " + checks["denial"])
    for token in checks["typos"] + checks["diacritics"] + checks["spelling"] + checks["synonyms"] + checks["phones"] + checks["dates"]:
        if token not in blob:
            errors.append("brak fragmentu: " + token)
    if not re.search(r"(?<![A-Za-z])ROS(?![A-Za-z0-9])", blob):
        errors.append("brak samodzielnego ROS")
    if len(person["lm"]) < 1800:
        errors.append(f"list {len(person['lm'])} znaków")
    kinds = [op["kind"] for op in person["opinions"]]
    if kinds.count("positive") != 1 or len(person["opinions"]) != 4:
        errors.append("zły układ opinii: " + str(kinds))
    if kinds.count("negative") not in (1, 2) or kinds.count("neutral") not in (1, 2):
        errors.append("zły podział opinii: " + str(kinds))
    if kinds.count("negative") + kinds.count("neutral") != 3:
        errors.append("opinie nie sumują się do 4")
    for index, op in enumerate(person["opinions"], start=1):
        if len(op["body"]) < 800:
            errors.append(f"O{index} {op['kind']} ma {len(op['body'])} znaków")
    for key in ("profile", "jobs", "education", "skills", "projects", "extra"):
        if key not in person["order"]:
            errors.append("CV bez sekcji " + key)
    return errors


def pdf_text(path):
    from pypdf import PdfReader
    reader = PdfReader(path)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def flat(text):
    return re.sub(r"\s+", " ", text)


def verify_pdfs(person):
    nn = person["nn"]
    errors = []
    cv = flat(pdf_text(os.path.join(OUT, f"0504{nn}_CV.pdf")))
    lm = flat(pdf_text(os.path.join(OUT, f"0504{nn}_LM.pdf")))
    opinions = flat("\n".join(
        pdf_text(os.path.join(OUT, f"0504{nn}_O{i}.pdf")) for i in range(1, 5)
    ))
    whole = "\n".join((cv, lm, opinions))
    checks = person["checks"]
    if checks["cv_claim"] not in cv:
        errors.append("PDF CV bez tezy")
    if checks["denial"] not in opinions:
        errors.append("PDF opinii bez zaprzeczenia")
    if len(lm) < 1800:
        errors.append(f"PDF listu ma {len(lm)} znaków")
    for index in range(1, 5):
        text = pdf_text(os.path.join(OUT, f"0504{nn}_O{index}.pdf"))
        if len(text) < 800:
            errors.append(f"PDF O{index} ma {len(text)} znaków")
    for token in checks["typos"] + checks["diacritics"] + checks["spelling"] + checks["synonyms"]:
        if token not in whole:
            errors.append("PDF bez: " + token)
    if not re.search(r"(?<![A-Za-z])ROS(?![A-Za-z0-9])", whole):
        errors.append("PDF bez samodzielnego ROS")
    return errors


def main():
    os.makedirs(OUT, exist_ok=True)
    register_fonts()
    if len(CANDIDATES) != 18:
        raise SystemExit(f"oczekiwano 18 kandydatów, jest {len(CANDIDATES)}")
    failed = False
    for person in CANDIDATES:
        errors = validate(person)
        nn = person["nn"]
        theme = THEMES[person["theme_index"]]
        if errors:
            failed = True
            print(f"{nn} BŁĘDY:")
            for err in errors:
                print("  -", err)
            continue
        build_cv(person, theme, os.path.join(OUT, f"0504{nn}_CV.pdf"))
        build_lm(person, theme, os.path.join(OUT, f"0504{nn}_LM.pdf"))
        for index, opinion in enumerate(person["opinions"], start=1):
            build_opinion(
                person, opinion, theme,
                os.path.join(OUT, f"0504{nn}_O{index}.pdf"),
                index,
            )
        pdf_errors = verify_pdfs(person)
        if pdf_errors:
            failed = True
            print(f"{nn} PDF:")
            for err in pdf_errors:
                print("  -", err)
            continue
        print(
            f"0504{nn}  {person['name'][:28]:<28}  LM {len(person['lm']):4d}  "
            + "  ".join(f"O{i}:{len(op['body'])}" for i, op in enumerate(person["opinions"], 1))
        )
    files = sorted(name for name in os.listdir(OUT) if name.endswith(".pdf"))
    print(f"plików PDF: {len(files)} w {OUT}")
    if failed or len(files) != 108:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
