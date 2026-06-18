# -*- coding: utf-8 -*-
import os
import re
from datetime import date

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = r"C:\Users\ziema\prozessliste"
INDEX = os.path.join(ROOT, "prozessinventur", "abteilungen", "einkauf", "_index.md")
PROC_DIR = os.path.join(ROOT, "prozessinventur", "abteilungen", "einkauf", "prozesse")
OUTPUT = os.path.join(ROOT, "Prozessinventur_Einkauf_Inventurliste.pdf")


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def clean(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("Ã¶", "oe").replace("Ã¤", "ae").replace("Ã¼", "ue")
    text = text.replace("Ã–", "Oe").replace("Ã„", "Ae").replace("Ãœ", "Ue")
    text = text.replace("ÃŸ", "ss")
    text = text.replace("â‚¬", "EUR").replace("€", "EUR")
    text = text.replace("â€“", "-").replace("–", "-").replace("—", "-")
    text = text.replace("â†’", "->").replace("→", "->")
    text = text.replace("Â·", "·")
    return text


def plain(text):
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    return clean(text.strip())


def parse_index():
    rows = []
    for line in read_text(INDEX).splitlines():
        if not line.startswith("| EK-"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 5:
            continue
        rows.append(
            {
                "id": parts[0],
                "ebene": parts[1],
                "name": plain(parts[2]),
                "status": parts[3],
                "file": parts[4],
            }
        )
    return rows


def find_file(row):
    direct = os.path.join(PROC_DIR, row["file"])
    if os.path.exists(direct):
        return direct
    for fname in os.listdir(PROC_DIR):
        if fname.startswith(row["id"] + "-") and fname.endswith(".md"):
            return os.path.join(PROC_DIR, fname)
    return direct


def meta(text, key, default="-"):
    m = re.search(rf"^{re.escape(key)}:\s*(.+)$", text, re.MULTILINE)
    return plain(m.group(1)) if m else default


def section(text, name):
    m = re.search(rf"^## {re.escape(name)}\s*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def bullets(block):
    items = []
    for line in block.splitlines():
        s = line.strip()
        if s.startswith("- "):
            items.append(plain(s[2:]))
        elif re.match(r"^\d+\.\s+", s):
            items.append(plain(re.sub(r"^\d+\.\s+", "", s)))
    return items


def strip_label(item):
    return re.sub(
        r"^(Input \d+|Output \d+|Frage \d+(?: \(.*?\))?|Trigger|Vorprozess\(e\)|Folgeprozess\(e\)|Hauptrolle / Owner|Systeme / Masken / Listen):\s*",
        "",
        item,
    )


def field_items(text, section_name, max_items=None):
    vals = [strip_label(x) for x in bullets(section(text, section_name))]
    vals = [v for v in vals if v and v.lower() != "tbd"]
    if max_items:
        vals = vals[:max_items]
    return vals


def bullet_paragraph(items, style):
    if not items:
        return Paragraph("-", style)
    body = "<br/>".join("- " + x for x in items)
    return Paragraph(body, style)


def first_kurzbild(text):
    vals = field_items(text, "Kurzbild")
    for prefix in ("Zweck / Ergebnis:", "Zweck:"):
        for item in vals:
            if item.startswith(prefix):
                return item.split(":", 1)[1].strip()
    return vals[0] if vals else "-"


def one_line_from_einordnung(text, label):
    for item in bullets(section(text, "Einordnung")):
        if item.startswith(label + ":"):
            return plain(item.split(":", 1)[1])
    return "-"


def process_data(row):
    path = find_file(row)
    txt = read_text(path) if os.path.exists(path) else ""
    return {
        "id": row["id"],
        "name": meta(txt, "prozessname", row["name"]),
        "ebene": meta(txt, "ebene", row["ebene"]),
        "status": meta(txt, "status", row["status"]),
        "pct": meta(txt, "vollstaendigkeit_pct", "-"),
        "cluster": meta(txt, "cluster", "-"),
        "owner": meta(txt, "owner_rolle", "-"),
        "beschreibung": first_kurzbild(txt),
        "trigger": one_line_from_einordnung(txt, "Trigger"),
        "vorprozess": one_line_from_einordnung(txt, "Vorprozess(e)"),
        "folgeprozess": one_line_from_einordnung(txt, "Folgeprozess(e)"),
        "input": field_items(txt, "Input"),
        "output": field_items(txt, "Output"),
        "rollen": field_items(txt, "Rollen"),
        "systeme": field_items(txt, "Systeme und Daten", max_items=5),
        "regeln": field_items(txt, "Entscheidungen und Regeln", max_items=5),
        "offen": field_items(txt, "Offene Fragen", max_items=4),
    }


BASE = ParagraphStyle("base", fontName="Helvetica", fontSize=8.2, leading=10.2)
SMALL = ParagraphStyle("small", parent=BASE, fontSize=7.4, leading=9.2)
LABEL = ParagraphStyle("label", parent=BASE, fontName="Helvetica-Bold", textColor=colors.HexColor("#334155"))
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=colors.HexColor("#1F2937"))
SUB = ParagraphStyle("sub", fontName="Helvetica", fontSize=9, leading=12, textColor=colors.HexColor("#475569"))
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11, leading=13, textColor=colors.HexColor("#111827"))
CENTER = ParagraphStyle("center", parent=BASE, alignment=TA_CENTER)


def p(text, style=BASE):
    return Paragraph(clean(str(text)), style)


def add_process(story, data):
    status_color = {
        "kandidat": colors.HexColor("#FFF3CD"),
        "beschrieben": colors.HexColor("#D1ECF1"),
        "validiert": colors.HexColor("#D4EDDA"),
    }.get(data["status"], colors.white)

    heading = Table(
        [[p(f'{data["id"]} · {data["name"]}', H2), p(data["status"], CENTER), p(f'{data["pct"]} %', CENTER)]],
        colWidths=[13.7 * cm, 2.7 * cm, 2.0 * cm],
    )
    heading.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#E5E7EB")),
                ("BACKGROUND", (1, 0), (1, 0), status_color),
                ("BACKGROUND", (2, 0), (2, 0), colors.HexColor("#F8FAFC")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )

    rows = [
        [p("Kurzbeschreibung", LABEL), p(data["beschreibung"])],
        [p("Cluster / Owner", LABEL), p(f'{data["cluster"]} / {data["owner"]}')],
        [p("Trigger", LABEL), p(data["trigger"])],
        [p("Input", LABEL), bullet_paragraph(data["input"], SMALL)],
        [p("Output", LABEL), bullet_paragraph(data["output"], SMALL)],
        [p("Rollen", LABEL), bullet_paragraph(data["rollen"], SMALL)],
        [p("Systeme / Daten", LABEL), bullet_paragraph(data["systeme"], SMALL)],
        [p("Regeln / Entscheidungen", LABEL), bullet_paragraph(data["regeln"], SMALL)],
        [p("Vor- / Folgeprozess", LABEL), p(f'{data["vorprozess"]}<br/>{data["folgeprozess"]}', SMALL)],
        [p("Offene Punkte", LABEL), bullet_paragraph(data["offen"], SMALL)],
    ]
    table = Table(rows, colWidths=[3.7 * cm, 14.7 * cm])
    table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F8FAFC")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(KeepTogether([heading, table, Spacer(1, 0.25 * cm)]))


def main():
    rows = parse_index()
    processes = [process_data(row) for row in rows]

    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=1.3 * cm,
        rightMargin=1.3 * cm,
        topMargin=1.3 * cm,
        bottomMargin=1.3 * cm,
        title="Prozessinventur Einkauf - Inventurliste",
        author="Boening Automationstechnologie",
    )

    described = sum(1 for x in processes if x["status"] == "beschrieben")
    candidates = sum(1 for x in processes if x["status"] == "kandidat")

    story = [
        p("Prozessinventur Einkauf - Inventurliste", TITLE),
        p(
            f"Boening Automationstechnologie · Stand 10.06.2026 · {len(processes)} Prozesse · "
            f"{described} beschrieben · {candidates} Kandidat · Einkauf 82 % · Lager 0 % · Gesamt 41 %",
            SUB,
        ),
        Spacer(1, 0.35 * cm),
        p(
            "Hinweis: Die Liste bildet den aktuellen Inventurstand ab. EK-020 Lieferantenbewertung ist bewusst noch Kandidat; "
            "der restliche Einkauf wurde ohne weiteren Prozessfund geprueft.",
            BASE,
        ),
        Spacer(1, 0.35 * cm),
    ]

    for idx, data in enumerate(processes):
        add_process(story, data)
        if idx in (10, 21):
            story.append(PageBreak())

    story.append(Spacer(1, 0.25 * cm))
    story.append(p(f"Erstellt am {date.today().strftime('%d.%m.%Y')} aus den Prozessdateien im Repository.", SUB))
    doc.build(story)
    print(OUTPUT)


if __name__ == "__main__":
    main()
