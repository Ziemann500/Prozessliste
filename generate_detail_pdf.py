# -*- coding: utf-8 -*-
import os, re
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer

OUTPUT  = r"C:\Users\ziema\prozessliste\Einkauf_Prozessliste_Detail.pdf"
PROC_DIR = r"C:\Users\ziema\prozessliste\prozessinventur\abteilungen\einkauf\prozesse"

def extract_field(text, heading):
    pattern = rf"## {re.escape(heading)}\n(.*?)(?=\n##|\Z)"
    m = re.search(pattern, text, re.DOTALL)
    if not m:
        return "–"
    block = m.group(1).strip()
    lines = [l.strip() for l in block.splitlines() if l.strip().startswith("- ")]
    items = [re.sub(r"^(Input \d+|Output \d+|Trigger|Folgeprozess\(e\)|Vorprozess\(e\)):\s*", "", l[2:].strip()) for l in lines]
    cleaned = [i for i in items if i and i != "tbd"]
    return "\n".join(cleaned) if cleaned else "–"

def extract_re(text, pattern):
    m = re.search(pattern, text)
    if m:
        val = m.group(1).strip()
        return val if val and val != "tbd" else "–"
    return "–"

def extract_meta(text, key):
    m = re.search(rf"^{re.escape(key)}:\s*(.+)", text, re.MULTILINE)
    return m.group(1).strip() if m else "–"

files = sorted(f for f in os.listdir(PROC_DIR) if f.endswith(".md"))
processes = []
for fname in files:
    with open(os.path.join(PROC_DIR, fname), encoding="utf-8") as fh:
        content = fh.read()
    if extract_meta(content, "abteilung").lower() != "einkauf":
        continue
    processes.append((
        extract_meta(content, "id"),
        extract_meta(content, "prozessname"),
        extract_meta(content, "status"),
        extract_re(content, r"- Trigger:\s*(.+)"),
        extract_field(content, "Input"),
        extract_field(content, "Output"),
        extract_re(content, r"- Vorprozess\(e\):\s*(.+)"),
        extract_re(content, r"- Folgeprozess\(e\):\s*(.+)"),
    ))

STATUS_COLOR = {
    "kandidat":    colors.HexColor("#FFF3CD"),
    "beschrieben": colors.HexColor("#D1ECF1"),
    "validiert":   colors.HexColor("#D4EDDA"),
}
DARK = colors.HexColor("#2C3E50")
GREY = colors.HexColor("#CCCCCC")

def sty(size=8, bold=False, color=colors.black, leading=None):
    return ParagraphStyle(
        f"s{size}{'b' if bold else ''}c{str(color)[:8]}",
        fontSize=size,
        fontName="Helvetica-Bold" if bold else "Helvetica",
        textColor=color,
        leading=leading or size * 1.35,
        spaceAfter=0,
    )

hdr_s  = sty(8,   bold=True, color=colors.white)
id_s   = sty(8,   bold=True)
cell_s = sty(7.5)
lbl_s  = sty(7,   bold=True, color=colors.HexColor("#444444"))
ft_s   = sty(7,   color=colors.HexColor("#888888"))
ti_s   = sty(14,  bold=True)
su_s   = sty(9,   color=colors.HexColor("#555555"))

# Landscape A4: available width = 29.7 - 2*1.5 = 26.7 cm
doc = SimpleDocTemplate(
    OUTPUT, pagesize=landscape(A4),
    leftMargin=1.5*cm, rightMargin=1.5*cm,
    topMargin=1.8*cm, bottomMargin=1.8*cm
)

CW = [1.5*cm, 5.0*cm, 3.5*cm, 3.0*cm, 3.0*cm, 5.1*cm, 5.1*cm]  # = 26.2 cm ✓

story = [
    Paragraph("Prozessinventur Einkauf – Detailübersicht mit Trigger, Input, Output", ti_s),
    Paragraph(f"Böning Automationstechnologie  ·  Stand: 09.05.2026  ·  {len(processes)} Teilprozesse (L3)", su_s),
    Spacer(1, 0.35*cm),
]

header = [
    Paragraph("ID",          hdr_s),
    Paragraph("Prozessname", hdr_s),
    Paragraph("Trigger",     hdr_s),
    Paragraph("Input",       hdr_s),
    Paragraph("Output",      hdr_s),
    Paragraph("Vorgänger",   hdr_s),
    Paragraph("Nachfolger",  hdr_s),
]

table_data = [header]
row_styles = []
for i, (pid, name, status, trigger, inp, out, vor, folge) in enumerate(processes):
    bg = STATUS_COLOR.get(status, colors.white)
    def br(t): return Paragraph(t.replace("\n", "<br/>"), cell_s)
    table_data.append([
        Paragraph(pid,  id_s),
        br(name),
        br(trigger),
        br(inp),
        br(out),
        br(vor),
        br(folge),
    ])
    row_styles.append(("BACKGROUND", (0, i+1), (-1, i+1), bg))

tbl = Table(table_data, colWidths=CW, repeatRows=1)
tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (-1,0), DARK),
    ("GRID",          (0,0), (-1,-1), 0.4, GREY),
    ("LINEBELOW",     (0,0), (-1,0), 1, DARK),
    ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING",   (0,0), (-1,-1), 5),
    ("RIGHTPADDING",  (0,0), (-1,-1), 5),
    ("TOPPADDING",    (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
] + row_styles))

story.append(tbl)
story.append(Spacer(1, 0.4*cm))

leg_cw = [2.0*cm, 3.5*cm, 3.5*cm, 3.5*cm]
leg = Table([[
    Paragraph("Status:", lbl_s),
    Paragraph("  kandidat",    cell_s),
    Paragraph("  beschrieben", cell_s),
    Paragraph("  validiert",   cell_s),
]], colWidths=leg_cw)
leg.setStyle(TableStyle([
    ("BACKGROUND",    (1,0),(1,0), STATUS_COLOR["kandidat"]),
    ("BACKGROUND",    (2,0),(2,0), STATUS_COLOR["beschrieben"]),
    ("BACKGROUND",    (3,0),(3,0), STATUS_COLOR["validiert"]),
    ("BOX",           (1,0),(3,0), 0.4, GREY),
    ("LEFTPADDING",   (0,0),(-1,-1), 5),
    ("TOPPADDING",    (0,0),(-1,-1), 3),
    ("BOTTOMPADDING", (0,0),(-1,-1), 3),
]))
story.append(leg)

doc.build(story)
print(f"PDF erstellt: {OUTPUT}")
