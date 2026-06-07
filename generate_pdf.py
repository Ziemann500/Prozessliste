from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.enums import TA_LEFT, TA_CENTER

output_path = r"C:\Users\ziema\prozessliste\Einkauf_Prozessliste.pdf"

doc = SimpleDocTemplate(
    output_path,
    pagesize=A4,
    leftMargin=2*cm, rightMargin=2*cm,
    topMargin=2*cm, bottomMargin=2*cm
)

styles = getSampleStyleSheet()
title_style = ParagraphStyle("title", fontSize=14, fontName="Helvetica-Bold", spaceAfter=6)
subtitle_style = ParagraphStyle("subtitle", fontSize=10, fontName="Helvetica", spaceAfter=12, textColor=colors.HexColor("#555555"))
cell_style = ParagraphStyle("cell", fontSize=8.5, fontName="Helvetica", leading=11)
cell_bold = ParagraphStyle("cellb", fontSize=8.5, fontName="Helvetica-Bold", leading=11)
header_style = ParagraphStyle("header", fontSize=9, fontName="Helvetica-Bold", textColor=colors.white, leading=11)
footer_style = ParagraphStyle("footer", fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#888888"))

STATUS_COLOR = {
    "kandidat":    colors.HexColor("#FFF3CD"),
    "beschrieben": colors.HexColor("#D1ECF1"),
    "validiert":   colors.HexColor("#D4EDDA"),
}

STATUS_TEXT = {
    "kandidat":    "kandidat",
    "beschrieben": "beschrieben",
    "validiert":   "validiert",
}

processes = [
    ("EK-001", "Bestellvorschlag generieren",                       "kandidat",    "Bedarf / Entstehung"),
    ("EK-002", "Bedarfe verteilen",                                  "beschrieben", "Bedarf / Entstehung"),
    ("EK-003", "Einkaufsmenge festlegen",                            "beschrieben", "Prüfung / Mengenfestlegung"),
    ("EK-004", "Anfragen erstellen und versenden",                   "kandidat",    "Anfragewesen / RFQ"),
    ("EK-005", "Angebote auswerten und Lieferant auswählen",         "kandidat",    "Lieferanten- und Herstellerauswahl"),
    ("EK-006", "Bestellung erzeugen und auslösen",                   "beschrieben", "Bestellung / Freigabe"),
    ("EK-007", "Sonderbestellung durchführen",                       "beschrieben", "Bestellung / Freigabe"),
    ("EK-008", "Auftragsbestätigung pflegen",                        "beschrieben", "Terminverfolgung"),
    ("EK-009", "AB-Anmahnungen versenden",                           "beschrieben", "Terminverfolgung"),
    ("EK-010", "Lieferanmahnungen versenden",                        "beschrieben", "Terminverfolgung"),
    ("EK-011", "Angebots-Anmahnungen versenden",                     "beschrieben", "Anfragewesen / RFQ"),
    ("EK-012", "Fehlteileliste erstellen und Fehlteile-Meeting",     "beschrieben", "Terminverfolgung / Engpass"),
    ("EK-014", "Hersteller-Lieferantenmatrix pflegen",               "beschrieben", "Stammdaten"),
    ("EK-015", "Angebotspreise erfassen",                            "beschrieben", "Stammdaten / Preise"),
    ("EK-016", "Reklamation bearbeiten",                             "beschrieben", "Reklamationen"),
    ("EK-017", "Rahmenbestellung abschließen und verwalten",         "beschrieben", "Bestellung / Freigabe"),
    ("EK-018", "Lieferantenbesuche durchführen",                     "kandidat",    "Stammdaten"),
    ("EK-019", "Einkaufsseitige EOL-Erkennung und Meldung",          "beschrieben", "EOL & Abkündigung"),
    ("EK-020", "Lieferantenbewertung durchführen",                   "kandidat",    "Stammdaten"),
    ("EK-021", "Liefertermin vorziehen",                              "beschrieben", "Bestelländerung & Steuerung"),
    ("EK-022", "Neuen Lieferanten qualifizieren und anlegen",        "beschrieben", "Stammdaten"),
    ("EK-023", "Teillieferung vorab abrufen",                        "kandidat",    "Bestelländerung & Steuerung"),
    ("EK-024", "Bestellposition stornieren",                         "kandidat",    "Bestelländerung & Steuerung"),
    ("EK-025", "Bestellmenge erhöhen",                               "kandidat",    "Bestelländerung & Steuerung"),
    ("EK-026", "LTB-Entscheidung koordinieren",                      "beschrieben", "EOL & Abkündigung"),
    ("EK-027", "LTB-Bestellung und Artikelsperrung",                 "beschrieben", "EOL & Abkündigung"),
    ("EK-028", "Materialkosten für neue Geräte ermitteln",           "beschrieben", "Stammdaten & Konditionen"),
    ("EK-029", "Interne Auskünfte erteilen",                         "beschrieben", "Stammdaten & Konditionen"),
    ("EK-030", "Reservierungen verwalten und anlegen",               "beschrieben", "Bestelländerung & Steuerung"),
    ("EK-031", "Rechnungsabweichung klären",                         "beschrieben", "Reklamationen"),
    ("EK-032", "Sicherheitsbestand pflegen und prüfen",              "kandidat",    "Stammdaten"),
    ("EK-033", "Broker-Beschaffung durchführen",                     "beschrieben", "Lieferanten- und Herstellerauswahl"),
]

col_widths = [1.7*cm, 7.5*cm, 2.8*cm, 5.0*cm]

header_row = [
    Paragraph("ID", header_style),
    Paragraph("Prozessname", header_style),
    Paragraph("Status", header_style),
    Paragraph("Cluster", header_style),
]

table_data = [header_row]
row_colors = []

for pk, pname, pstatus, pcluster in processes:
    row = [
        Paragraph(pk, cell_bold),
        Paragraph(pname, cell_style),
        Paragraph(STATUS_TEXT[pstatus], cell_style),
        Paragraph(pcluster, cell_style),
    ]
    table_data.append(row)
    row_colors.append(STATUS_COLOR[pstatus])

table = Table(table_data, colWidths=col_widths, repeatRows=1)

style_cmds = [
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2C3E50")),
    ("TEXTCOLOR",  (0, 0), (-1, 0), colors.white),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white]),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
    ("LINEBELOW", (0, 0), (-1, 0), 1, colors.HexColor("#2C3E50")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING",  (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING",   (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING",(0, 0), (-1, -1), 5),
]

for i, bg in enumerate(row_colors):
    style_cmds.append(("BACKGROUND", (0, i+1), (-1, i+1), bg))

table.setStyle(TableStyle(style_cmds))

legend_data = [
    [Paragraph("Legende:", cell_bold),
     Paragraph("", cell_style),
     Paragraph("", cell_style),
     Paragraph("", cell_style)],
    [Paragraph(" kandidat", cell_style),
     Paragraph(" beschrieben", cell_style),
     Paragraph(" validiert", cell_style),
     Paragraph("", cell_style)],
]
legend_table = Table(legend_data, colWidths=col_widths)
legend_style = [
    ("BACKGROUND", (0, 1), (0, 1), STATUS_COLOR["kandidat"]),
    ("BACKGROUND", (1, 1), (1, 1), STATUS_COLOR["beschrieben"]),
    ("BACKGROUND", (2, 1), (2, 1), STATUS_COLOR["validiert"]),
    ("BOX", (0, 1), (0, 1), 0.4, colors.HexColor("#CCCCCC")),
    ("BOX", (1, 1), (1, 1), 0.4, colors.HexColor("#CCCCCC")),
    ("BOX", (2, 1), (2, 1), 0.4, colors.HexColor("#CCCCCC")),
    ("LEFTPADDING",  (0, 0), (-1, -1), 4),
    ("TOPPADDING",   (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING",(0, 0), (-1, -1), 3),
]
legend_table.setStyle(TableStyle(legend_style))

story = [
    Paragraph("Prozessinventur Einkauf", title_style),
    Paragraph("Böning Automationstechnologie  ·  Stand: 14.05.2026  ·  32 Prozesse identifiziert", subtitle_style),
    Spacer(1, 0.3*cm),
    table,
    Spacer(1, 0.5*cm),
    legend_table,
    Spacer(1, 0.3*cm),
    Paragraph("Hinweis: Prozentstände sind heuristische Arbeitsstände. Noch offen: Rechnungsprüfung, Bestelländerungen, Neue Lieferanten anlegen.", footer_style),
]

doc.build(story)
print(f"PDF erstellt: {output_path}")
