# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer

OUTPUT = r"C:\Users\ziema\prozessliste\Einkauf_Prozessliste_Ebenen.pdf"

DARK   = colors.HexColor("#2C3E50")
GREY   = colors.HexColor("#CCCCCC")

STATUS_COLOR = {
    "kandidat":    colors.HexColor("#FFF3CD"),
    "beschrieben": colors.HexColor("#D1ECF1"),
    "validiert":   colors.HexColor("#D4EDDA"),
}
STATUS_DOT = {
    "kandidat":    colors.HexColor("#F0AD4E"),
    "beschrieben": colors.HexColor("#5BC0DE"),
    "validiert":   colors.HexColor("#5CB85C"),
}

L2_COLORS = {
    "Beschaffungsfluss":           colors.HexColor("#1A5276"),
    "Terminverfolgung & Engpass":  colors.HexColor("#145A32"),
    "Stammdaten & Konditionen":    colors.HexColor("#6E2F8A"),
    "Bestelländerung & Steuerung": colors.HexColor("#2E4053"),
    "EOL & Abkündigung":           colors.HexColor("#784212"),
    "Reklamationen & Sonderfälle": colors.HexColor("#7B241C"),
}
L2_BG = {
    "Beschaffungsfluss":           colors.HexColor("#D6EAF8"),
    "Terminverfolgung & Engpass":  colors.HexColor("#D5F5E3"),
    "Stammdaten & Konditionen":    colors.HexColor("#F5EEF8"),
    "Bestelländerung & Steuerung": colors.HexColor("#D5DBDB"),
    "EOL & Abkündigung":           colors.HexColor("#FDEBD0"),
    "Reklamationen & Sonderfälle": colors.HexColor("#FADBD8"),
}

# L2 → L3 structure
GROUPS = [
    ("Beschaffungsfluss", [
        ("EK-001", "Bestellvorschlag generieren",                  "kandidat"),
        ("EK-002", "Bedarfe verteilen",                             "beschrieben"),
        ("EK-003", "Einkaufsmenge festlegen",                       "beschrieben"),
        ("EK-004", "Anfragen erstellen und versenden",              "kandidat"),
        ("EK-005", "Angebote auswerten und Lieferant auswählen",    "kandidat"),
        ("EK-006", "Bestellung erzeugen und auslösen",              "beschrieben"),
        ("EK-017", "Rahmenbestellung abschließen und verwalten",    "beschrieben"),
        ("EK-007", "Sonderbestellung durchführen",                  "beschrieben"),
        ("EK-033", "Broker-Beschaffung durchführen",                "beschrieben"),
    ]),
    ("Terminverfolgung & Engpass", [
        ("EK-008", "Auftragsbestätigung pflegen",                   "beschrieben"),
        ("EK-009", "AB-Anmahnungen versenden",                      "beschrieben"),
        ("EK-010", "Lieferanmahnungen versenden",                   "beschrieben"),
        ("EK-011", "Angebots-Anmahnungen versenden",                "beschrieben"),
        ("EK-012", "Fehlteileliste erstellen und Fehlteile-Meeting","beschrieben"),
    ]),
    ("Stammdaten & Konditionen", [
        ("EK-014", "Hersteller-Lieferantenmatrix pflegen",          "beschrieben"),
        ("EK-015", "Angebotspreise erfassen",                       "beschrieben"),
        ("EK-018", "Lieferantenbesuche durchführen",                "kandidat"),
        ("EK-020", "Lieferantenbewertung durchführen",              "kandidat"),
        ("EK-022", "Neuen Lieferanten qualifizieren und anlegen",   "beschrieben"),
        ("EK-028", "Materialkosten für neue Geräte ermitteln",      "beschrieben"),
        ("EK-029", "Interne Auskünfte erteilen",                    "beschrieben"),
        ("EK-032", "Sicherheitsbestand pflegen und prüfen",         "kandidat"),
    ]),
    ("Bestelländerung & Steuerung", [
        ("EK-021", "Liefertermin vorziehen",                        "beschrieben"),
        ("EK-023", "Teillieferung vorab abrufen",                   "kandidat"),
        ("EK-024", "Bestellposition stornieren",                    "kandidat"),
        ("EK-025", "Bestellmenge erhöhen",                          "kandidat"),
        ("EK-030", "Reservierungen verwalten und anlegen",          "beschrieben"),
    ]),
    ("EOL & Abkündigung", [
        ("EK-019", "Einkaufsseitige EOL-Erkennung und Meldung",     "beschrieben"),
        ("EK-026", "LTB-Entscheidung koordinieren",                 "beschrieben"),
        ("EK-027", "LTB-Bestellung und Artikelsperrung",            "beschrieben"),
    ]),
    ("Reklamationen & Sonderfälle", [
        ("EK-016", "Reklamation bearbeiten",                        "beschrieben"),
        ("EK-031", "Rechnungsabweichung klären",                    "beschrieben"),
    ]),
]

def sty(size=8, bold=False, color=colors.black, leading=None, indent=0):
    return ParagraphStyle(
        f"s{size}{'b' if bold else ''}i{indent}",
        fontSize=size,
        fontName="Helvetica-Bold" if bold else "Helvetica",
        textColor=color,
        leading=leading or size * 1.35,
        leftIndent=indent,
    )

title_s    = sty(14, bold=True)
subtitle_s = sty(9,  color=colors.HexColor("#555555"))
hdr_s      = sty(8,  bold=True, color=colors.white)
l2_s       = sty(9,  bold=True, color=colors.white)
l3_id_s    = sty(8,  bold=True)
l3_name_s  = sty(8)
status_s   = sty(7.5)
ebene_s    = sty(7.5, color=colors.HexColor("#555555"))
footer_s   = sty(7,  color=colors.HexColor("#888888"))

CW = [1.4*cm, 1.4*cm, 9.1*cm, 3.0*cm, 2.5*cm]

doc = SimpleDocTemplate(
    OUTPUT, pagesize=A4,
    leftMargin=1.8*cm, rightMargin=1.8*cm,
    topMargin=2*cm, bottomMargin=2*cm
)

story = [
    Paragraph("Prozessinventur Einkauf – Prozessliste mit Ebenen", title_s),
    Paragraph("Böning Automationstechnologie  ·  Stand: 14.05.2026  ·  6 Hauptprozesse (L2) · 32 Teilprozesse (L3)", subtitle_s),
    Spacer(1, 0.35*cm),
]

# Header row
header = [
    Paragraph("L1", hdr_s),
    Paragraph("ID", hdr_s),
    Paragraph("Prozessname", hdr_s),
    Paragraph("Hauptprozess (L2)", hdr_s),
    Paragraph("Status", hdr_s),
]

table_data = [header]
table_styles = [
    ("BACKGROUND", (0,0), (-1,0), DARK),
    ("GRID",       (0,0), (-1,-1), 0.4, GREY),
    ("LINEBELOW",  (0,0), (-1,0), 1, DARK),
    ("VALIGN",     (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING",(0,0), (-1,-1), 6),
    ("RIGHTPADDING",(0,0),(-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING",(0,0),(-1,-1), 5),
]

row_idx = 1

for g_name, procs in GROUPS:
    l2_bg  = L2_BG[g_name]
    l2_col = L2_COLORS[g_name]
    group_start = row_idx

    for pid, pname, pstatus in procs:
        status_bg = STATUS_COLOR[pstatus]
        row = [
            Paragraph("L3", sty(7.5, color=colors.HexColor("#555555"))),
            Paragraph(pid,   sty(8, bold=True)),
            Paragraph(pname, sty(8)),
            Paragraph(g_name, sty(7.5, color=l2_col)),
            Paragraph(pstatus, sty(7.5)),
        ]
        table_data.append(row)
        table_styles += [
            ("BACKGROUND", (0, row_idx), (-1, row_idx), status_bg),
            ("BACKGROUND", (3, row_idx), (3, row_idx), l2_bg),
        ]
        row_idx += 1

    # Group separator line
    table_styles.append(
        ("LINEBELOW", (0, row_idx-1), (-1, row_idx-1), 1.2, l2_col)
    )

tbl = Table(table_data, colWidths=CW, repeatRows=1)
tbl.setStyle(TableStyle(table_styles))
story.append(tbl)

# Summary table
story.append(Spacer(1, 0.5*cm))

sum_data = [
    [Paragraph("Ebene", sty(8, bold=True, color=colors.white)),
     Paragraph("Anzahl", sty(8, bold=True, color=colors.white)),
     Paragraph("kandidat", sty(8, bold=True, color=colors.white)),
     Paragraph("beschrieben", sty(8, bold=True, color=colors.white)),
     Paragraph("validiert", sty(8, bold=True, color=colors.white))],
    [Paragraph("L1 – Domäne",            sty(8)), Paragraph("1",  sty(8)), Paragraph("–",sty(8)), Paragraph("–",sty(8)), Paragraph("–",sty(8))],
    [Paragraph("L2 – Hauptprozess",      sty(8)), Paragraph("6",  sty(8)), Paragraph("–",sty(8)), Paragraph("–",sty(8)), Paragraph("–",sty(8))],
    [Paragraph("L3 – Teilprozess",       sty(8)), Paragraph("32", sty(8)), Paragraph("9", sty(8)), Paragraph("23",sty(8)),Paragraph("0",sty(8))],
]
sum_tbl = Table(sum_data, colWidths=[4*cm, 2*cm, 2.5*cm, 2.5*cm, 2.5*cm])
sum_tbl.setStyle(TableStyle([
    ("BACKGROUND",    (0,0), (-1,0), DARK),
    ("BACKGROUND",    (0,1), (-1,1), colors.HexColor("#F8F9FA")),
    ("BACKGROUND",    (0,2), (-1,2), colors.HexColor("#F0F0F0")),
    ("BACKGROUND",    (0,3), (-1,3), colors.HexColor("#F8F9FA")),
    ("GRID",          (0,0), (-1,-1), 0.4, GREY),
    ("LEFTPADDING",   (0,0), (-1,-1), 6),
    ("RIGHTPADDING",  (0,0), (-1,-1), 6),
    ("TOPPADDING",    (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
]))
story.append(sum_tbl)

story.append(Spacer(1, 0.3*cm))

# Legend
leg_data = [[
    Paragraph("Status:", sty(7.5, bold=True)),
    Paragraph(" kandidat",    sty(7.5)),
    Paragraph(" beschrieben", sty(7.5)),
    Paragraph(" validiert",   sty(7.5)),
    Paragraph("", sty(7.5)),
]]
leg = Table(leg_data, colWidths=[1.8*cm, 3*cm, 3*cm, 3*cm, 2.7*cm])
leg.setStyle(TableStyle([
    ("BACKGROUND",    (1,0),(1,0), STATUS_COLOR["kandidat"]),
    ("BACKGROUND",    (2,0),(2,0), STATUS_COLOR["beschrieben"]),
    ("BACKGROUND",    (3,0),(3,0), STATUS_COLOR["validiert"]),
    ("BOX",           (1,0),(1,0), 0.4, GREY),
    ("BOX",           (2,0),(2,0), 0.4, GREY),
    ("BOX",           (3,0),(3,0), 0.4, GREY),
    ("LEFTPADDING",   (0,0),(-1,-1), 5),
    ("TOPPADDING",    (0,0),(-1,-1), 3),
    ("BOTTOMPADDING", (0,0),(-1,-1), 3),
]))
story.append(leg)
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    "Hinweis: EK-013 (Herstellerartikel freigeben) gehört zu Entwicklung, nicht Einkauf. Offene Kandidaten: Rechnungsprüfung · Dispositionsparameter · Projektbeschaffung.",
    footer_s
))

doc.build(story)
print(f"PDF erstellt: {OUTPUT}")
