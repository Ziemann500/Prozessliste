# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib import colors
from reportlab.pdfgen import canvas as pdfcanvas

OUTPUT = r"C:\Users\ziema\prozessliste\Einkauf_Prozessverbindungen.pdf"

W, H = landscape(A3)
M = 28

DARK = colors.HexColor("#263238")
GRID = colors.HexColor("#CFD8DC")
ARROW = colors.HexColor("#546E7A")
SUPPORT_ARROW = colors.HexColor("#90A4AE")
OPEN = colors.HexColor("#F9A825")
DONE = colors.HexColor("#26A69A")
BG = colors.HexColor("#FAFAFA")

CLUSTER = {
    "main": colors.HexColor("#E3F2FD"),
    "rfq": colors.HexColor("#E8F5E9"),
    "control": colors.HexColor("#FFF3E0"),
    "master": colors.HexColor("#F3E5F5"),
    "eol": colors.HexColor("#FCE4EC"),
    "claim": colors.HexColor("#FFEBEE"),
    "external": colors.HexColor("#ECEFF1"),
}


def txt(c, x, y, value, size=8, bold=False, color=DARK, align="center"):
    c.setFillColor(color)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    if align == "left":
        c.drawString(x, y, value)
    elif align == "right":
        c.drawRightString(x, y, value)
    else:
        c.drawCentredString(x, y, value)


def wrap(c, text, font, size, width):
    words = text.split()
    lines = []
    line = ""
    for word in words:
        test = (line + " " + word).strip()
        if c.stringWidth(test, font, size) <= width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def box(c, x, y, w, h, pid, name, status="beschrieben", fill=colors.white):
    c.setFillColor(colors.HexColor("#DADADA"))
    c.roundRect(x + 2, y - 2, w, h, 5, fill=1, stroke=0)
    c.setFillColor(fill)
    c.setStrokeColor(GRID)
    c.setLineWidth(0.8)
    c.roundRect(x, y, w, h, 5, fill=1, stroke=1)

    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 7.4)
    c.drawString(x + 6, y + h - 13, pid)

    dot = OPEN if status == "kandidat" else DONE
    c.setFillColor(dot)
    c.circle(x + w - 8, y + h - 9, 3.2, fill=1, stroke=0)

    c.setFillColor(DARK)
    c.setFont("Helvetica", 6.8)
    lines = wrap(c, name, "Helvetica", 6.8, w - 12)
    start_y = y + h - 26
    for i, line in enumerate(lines[:3]):
        c.drawString(x + 6, start_y - i * 8, line)


def band(c, x, y, w, h, title, fill):
    c.setFillColor(fill)
    c.setStrokeColor(colors.HexColor("#B0BEC5"))
    c.setLineWidth(0.8)
    c.roundRect(x, y, w, h, 8, fill=1, stroke=1)
    txt(c, x + 8, y + h - 13, title, size=7.5, bold=True, color=DARK, align="left")


def arrow(c, x1, y1, x2, y2, label=None, dashed=False, color=ARROW):
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(1.2)
    if dashed:
        c.setDash([4, 3])
    c.line(x1, y1, x2, y2)
    c.setDash([])

    # Arrow head for mostly horizontal/vertical/diagonal lines.
    import math

    angle = math.atan2(y2 - y1, x2 - x1)
    size = 6
    left = angle + math.pi * 0.82
    right = angle - math.pi * 0.82
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 + size * math.cos(left), y2 + size * math.sin(left))
    p.lineTo(x2 + size * math.cos(right), y2 + size * math.sin(right))
    p.close()
    c.drawPath(p, fill=1, stroke=0)

    if label:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        txt(c, mx, my + 5, label, size=5.8, color=color)


def legend(c):
    y = 18
    txt(c, M, y + 6, "Status:", size=7, bold=True, align="left")
    c.setFillColor(DONE)
    c.circle(M + 48, y + 8, 3.5, fill=1, stroke=0)
    txt(c, M + 56, y + 5, "beschrieben", size=7, align="left")
    c.setFillColor(OPEN)
    c.circle(M + 128, y + 8, 3.5, fill=1, stroke=0)
    txt(c, M + 136, y + 5, "offen / Kandidat", size=7, align="left")
    txt(
        c,
        W - M,
        y + 5,
        "Stand: 10.06.2026 | Einkauf 82 %, Lager 0 %, Gesamt 41 %",
        size=7,
        color=colors.HexColor("#607D8B"),
        align="right",
    )


def main():
    c = pdfcanvas.Canvas(OUTPUT, pagesize=landscape(A3))
    c.setFillColor(BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    c.setFillColor(DARK)
    c.roundRect(M, H - M - 32, W - 2 * M, 32, 6, fill=1, stroke=0)
    txt(
        c,
        W / 2,
        H - M - 20,
        "Einkauf - Verbindung der Prozesse",
        size=14,
        bold=True,
        color=colors.white,
    )
    txt(
        c,
        W / 2,
        H - M - 31,
        "Teiltransformation: Prozessdefinition vorbereitet, EK-020 bleibt offen",
        size=7.5,
        color=colors.HexColor("#ECEFF1"),
    )

    bw, bh = 92, 48
    gap = 16
    y_main = 690
    x0 = M + 24

    # Main flow
    main_items = [
        ("EK-001", "Bestellvorschlag generieren", "beschrieben"),
        ("EK-002", "Bedarfe verteilen", "beschrieben"),
        ("EK-003", "Einkaufsmenge festlegen", "beschrieben"),
        ("EK-004", "Anfragen erstellen und versenden", "beschrieben"),
        ("EK-015", "Angebotspreise erfassen", "beschrieben"),
        ("EK-005", "Angebote auswerten und Lieferant auswaehlen", "beschrieben"),
        ("EK-006", "Bestellung erzeugen und ausloesen", "beschrieben"),
        ("EK-008", "Auftragsbestaetigung pflegen", "beschrieben"),
    ]
    band(c, M, y_main - 18, W - 2 * M, bh + 36, "Operativer Hauptfluss", CLUSTER["main"])
    pos = {}
    for i, item in enumerate(main_items):
        x = x0 + i * (bw + gap)
        box(c, x, y_main, bw, bh, item[0], item[1], item[2], colors.white)
        pos[item[0]] = (x, y_main, bw, bh)
        if i > 0:
            px, py, pw, ph = pos[main_items[i - 1][0]]
            arrow(c, px + pw, py + ph / 2, x, y_main + bh / 2)

    # Control and change band
    y_ctrl = 565
    band(c, M, y_ctrl - 18, W - 2 * M, bh + 36, "Terminverfolgung, Engpass und Bestellaenderung", CLUSTER["control"])
    ctrl_items = [
        ("EK-009", "AB-Anmahnungen versenden", "beschrieben"),
        ("EK-010", "Lieferanmahnungen versenden", "beschrieben"),
        ("EK-012", "Fehlteileliste / Fehlteile-Meeting", "beschrieben"),
        ("EK-021", "Liefertermin vorziehen", "beschrieben"),
        ("EK-023", "Teillieferung vorab abrufen", "beschrieben"),
        ("EK-024", "Bestellposition stornieren", "beschrieben"),
        ("EK-025", "Bestellmenge erhoehen", "beschrieben"),
        ("EK-030", "Reservierungen verwalten", "beschrieben"),
    ]
    for i, item in enumerate(ctrl_items):
        x = x0 + i * (bw + gap)
        box(c, x, y_ctrl, bw, bh, item[0], item[1], item[2], colors.white)
        pos[item[0]] = (x, y_ctrl, bw, bh)
        if i in [1, 2, 3, 4]:
            px, py, pw, ph = pos[ctrl_items[i - 1][0]]
            arrow(c, px + pw, py + ph / 2, x, y_ctrl + bh / 2)

    # Special procurement band
    y_spec = 440
    band(c, M, y_spec - 18, W - 2 * M, bh + 36, "Sonderbeschaffung und Rahmen", CLUSTER["rfq"])
    spec_items = [
        ("EK-007", "Sonderbestellung durchfuehren", "beschrieben"),
        ("EK-017", "Rahmenbestellung abschliessen und verwalten", "beschrieben"),
        ("EK-033", "Broker-Beschaffung durchfuehren", "beschrieben"),
        ("EK-034", "Bevorratung Einkauf und Produktion", "beschrieben"),
        ("EK-011", "Angebots-Anmahnungen versenden", "beschrieben"),
    ]
    for i, item in enumerate(spec_items):
        x = x0 + i * (bw + gap)
        box(c, x, y_spec, bw, bh, item[0], item[1], item[2], colors.white)
        pos[item[0]] = (x, y_spec, bw, bh)

    # Master data band
    y_master = 315
    band(c, M, y_master - 18, W - 2 * M, bh + 36, "Stammdaten, Konditionen und interne Auskuenfte", CLUSTER["master"])
    master_items = [
        ("EK-014", "Hersteller-Lieferantenmatrix pflegen", "beschrieben"),
        ("EK-022", "Neuen Lieferanten qualifizieren und anlegen", "beschrieben"),
        ("EK-018", "Lieferantenbesuche durchfuehren", "beschrieben"),
        ("EK-020", "Lieferantenbewertung durchfuehren", "kandidat"),
        ("EK-028", "Materialkosten fuer neue Geraete ermitteln", "beschrieben"),
        ("EK-029", "Interne Auskuenfte erteilen", "beschrieben"),
        ("EK-032", "Sicherheitsbestand pflegen und pruefen", "beschrieben"),
    ]
    for i, item in enumerate(master_items):
        x = x0 + i * (bw + gap)
        box(c, x, y_master, bw, bh, item[0], item[1], item[2], colors.white)
        pos[item[0]] = (x, y_master, bw, bh)

    # EOL and claim band
    y_low = 165
    band(c, M, y_low - 18, 548, bh + 36, "EOL, LTB und Abkuendigung", CLUSTER["eol"])
    eol_items = [
        ("EK-019", "EOL-Erkennung und Meldung", "beschrieben"),
        ("EK-026", "LTB-Entscheidung koordinieren", "beschrieben"),
        ("EK-027", "LTB-Bestellung und Artikelsperrung", "beschrieben"),
    ]
    for i, item in enumerate(eol_items):
        x = x0 + i * (bw + gap)
        box(c, x, y_low, bw, bh, item[0], item[1], item[2], colors.white)
        pos[item[0]] = (x, y_low, bw, bh)
        if i > 0:
            px, py, pw, ph = pos[eol_items[i - 1][0]]
            arrow(c, px + pw, py + ph / 2, x, y_low + bh / 2)

    x_claim = M + 585
    band(c, x_claim, y_low - 18, W - M - x_claim, bh + 36, "Reklamation und Rechnungsabweichung", CLUSTER["claim"])
    claim_items = [
        ("EK-016", "Reklamation bearbeiten", "beschrieben"),
        ("EK-031", "Rechnungsabweichung klaeren", "beschrieben"),
    ]
    for i, item in enumerate(claim_items):
        x = x_claim + 24 + i * (bw + gap)
        box(c, x, y_low, bw, bh, item[0], item[1], item[2], colors.white)
        pos[item[0]] = (x, y_low, bw, bh)

    # Cross-process connections.
    def bottom(pid):
        x, y, w, h = pos[pid]
        return x + w / 2, y

    def top(pid):
        x, y, w, h = pos[pid]
        return x + w / 2, y + h

    def right(pid):
        x, y, w, h = pos[pid]
        return x + w, y + h / 2

    def left(pid):
        x, y, w, h = pos[pid]
        return x, y + h / 2

    arrow(c, *bottom("EK-006"), *top("EK-009"), "AB fehlt")
    arrow(c, *bottom("EK-008"), *top("EK-010"), "Termin kritisch")
    arrow(c, *bottom("EK-010"), *top("EK-012"), "Fehlteil")
    arrow(c, *right("EK-012"), *left("EK-021"), "Massnahme")
    arrow(c, *right("EK-021"), *left("EK-023"))
    arrow(c, *right("EK-023"), *left("EK-024"), color=SUPPORT_ARROW)
    arrow(c, *right("EK-024"), *left("EK-025"), color=SUPPORT_ARROW)
    arrow(c, *top("EK-030"), *bottom("EK-001"), "Bedarf / Reservierung", dashed=True, color=SUPPORT_ARROW)

    arrow(c, *top("EK-007"), *bottom("EK-006"), "Bestellung")
    arrow(c, *top("EK-017"), *bottom("EK-001"), "Rahmenbedarf", dashed=True, color=SUPPORT_ARROW)
    arrow(c, *top("EK-033"), *bottom("EK-006"), "Brokerfall")
    arrow(c, *top("EK-034"), *bottom("EK-006"), "Wiederbeschaffung")
    arrow(c, *top("EK-011"), *bottom("EK-015"), "Angebot")

    arrow(c, *top("EK-014"), *bottom("EK-004"), "Lieferantenzuordnung", dashed=True, color=SUPPORT_ARROW)
    arrow(c, *top("EK-022"), *bottom("EK-014"), "neuer Lieferant", dashed=True, color=SUPPORT_ARROW)
    arrow(c, *top("EK-018"), *bottom("EK-022"), "Qualifizierung", dashed=True, color=SUPPORT_ARROW)
    arrow(c, *top("EK-020"), *bottom("EK-014"), "Bewertung", dashed=True, color=SUPPORT_ARROW)
    arrow(c, *top("EK-032"), *bottom("EK-001"), "Parameter", dashed=True, color=SUPPORT_ARROW)

    arrow(c, *right("EK-019"), *left("EK-026"))
    arrow(c, *right("EK-026"), *left("EK-027"))
    arrow(c, *top("EK-027"), *bottom("EK-006"), "LTB-Bestellung")
    arrow(c, *top("EK-016"), *bottom("EK-006"), "Ersatzlieferung")
    arrow(c, *top("EK-031"), *bottom("EK-006"), "Preis-/Mengenabweichung", dashed=True, color=SUPPORT_ARROW)

    # External hints
    ext_y = 82
    band(c, M, ext_y - 10, W - 2 * M, 36, "Schnittstellen ausserhalb Einkauf: Lager / Wareneingang, Produktion, Entwicklung, Verwaltung, Vertrieb / Projektierung", CLUSTER["external"])
    arrow(c, pos["EK-016"][0] + bw / 2, pos["EK-016"][1], pos["EK-016"][0] + bw / 2, ext_y + 26, "Lager/Produktion", dashed=True, color=SUPPORT_ARROW)
    arrow(c, pos["EK-031"][0] + bw / 2, pos["EK-031"][1], pos["EK-031"][0] + bw / 2, ext_y + 26, "Verwaltung", dashed=True, color=SUPPORT_ARROW)
    arrow(c, pos["EK-026"][0] + bw / 2, pos["EK-026"][1], pos["EK-026"][0] + bw / 2, ext_y + 26, "Entwicklung/GL", dashed=True, color=SUPPORT_ARROW)

    legend(c)
    c.showPage()
    c.save()
    print(f"PDF erstellt: {OUTPUT}")


if __name__ == "__main__":
    main()
