# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.pdfgen import canvas as pdfcanvas

OUTPUT = r"C:\Users\ziema\prozessliste\Einkauf_Prozesslandschaft.pdf"

W, H = landscape(A4)   # 841.9 x 595.3 pt
M = 18
LABEL_W = 22

C_DARK    = colors.HexColor("#2C3E50")
C_FLOW    = colors.HexColor("#D6EAF8")
C_CONTROL = colors.HexColor("#D5F5E3")
C_SPECIAL = colors.HexColor("#FAE5D3")
C_MASTER  = colors.HexColor("#F5EEF8")
C_EOL     = colors.HexColor("#FDEBD0")
C_CLAIM   = colors.HexColor("#FADBD8")
BORDER    = colors.HexColor("#AAAAAA")

STATUS_DOT = {
    "kandidat":    colors.HexColor("#F0AD4E"),
    "beschrieben": colors.HexColor("#5BC0DE"),
    "validiert":   colors.HexColor("#5CB85C"),
}

BW  = 65   # process box width
BH  = 60   # process box height
GAP = 6    # gap between boxes

def rr(c, x, y, w, h, fill, r=4, sc=BORDER, sw=0.5):
    c.setFillColor(fill)
    c.setStrokeColor(sc)
    c.setLineWidth(sw)
    c.roundRect(x, y, w, h, r, fill=1, stroke=1)

def txt(c, x, y, text, size=7, bold=False, color=C_DARK, align="center"):
    c.setFillColor(color)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    if align == "center": c.drawCentredString(x, y, text)
    elif align == "left":  c.drawString(x, y, text)
    else:                  c.drawRightString(x, y, text)

def wrapped_txt(c, cx, y, text, size=5.8, bold=False, color=C_DARK, max_w=56):
    fn = "Helvetica-Bold" if bold else "Helvetica"
    c.setFillColor(color)
    c.setFont(fn, size)
    words = text.split()
    lines, line = [], ""
    for w in words:
        test = (line + " " + w).strip()
        if c.stringWidth(test, fn, size) <= max_w:
            line = test
        else:
            if line: lines.append(line)
            line = w
    if line: lines.append(line)
    lh = size * 1.25
    y0 = y + (len(lines) - 1) * lh / 2
    for ln in lines:
        c.drawCentredString(cx, y0, ln)
        y0 -= lh

def process_box(c, x, y, name, pid, status, bw=None):
    w = bw if bw is not None else BW
    rr(c, x, y, w, BH, colors.white, r=4, sc=colors.HexColor("#CCCCCC"), sw=0.5)
    dot = STATUS_DOT.get(status, colors.grey)
    c.setFillColor(dot)
    c.circle(x + w - 5, y + BH - 5, 2.8, fill=1, stroke=0)
    txt(c, x + w/2, y + BH - 13, pid, size=6.2, bold=True)
    wrapped_txt(c, x + w/2, y + BH/2 - 4, name, max_w=w - 8)

def arrow_h(c, x1, y, x2):
    c.setStrokeColor(colors.HexColor("#7F8C8D"))
    c.setLineWidth(1.2)
    c.line(x1, y, x2 - 4, y)
    c.setFillColor(colors.HexColor("#7F8C8D"))
    p = c.beginPath()
    p.moveTo(x2, y); p.lineTo(x2-5, y+3); p.lineTo(x2-5, y-3); p.close()
    c.drawPath(p, fill=1, stroke=0)

def arrow_v(c, x, y_top, y_bot, dashed=False):
    col = colors.HexColor("#5D6D7E")
    c.setStrokeColor(col)
    c.setLineWidth(0.9)
    if dashed: c.setDash([3, 3])
    c.line(x, y_top, x, y_bot + 4)
    c.setDash([])
    c.setFillColor(col)
    p = c.beginPath()
    p.moveTo(x, y_bot); p.lineTo(x-3, y_bot+5); p.lineTo(x+3, y_bot+5); p.close()
    c.drawPath(p, fill=1, stroke=0)

def band_label(c, x, y, h, label, fill):
    rr(c, x, y, LABEL_W, h, fill, r=3, sc=colors.HexColor("#888888"), sw=0.4)
    c.setFillColor(colors.HexColor("#555555"))
    c.setFont("Helvetica-Bold", 6.5)
    c.saveState()
    c.translate(x + 9, y + h/2)
    c.rotate(90)
    c.drawCentredString(0, 0, label)
    c.restoreState()

def sub_band(c, x, y, w, h, fill, sc, label, lc):
    rr(c, x, y, w, h, fill, r=4, sc=sc, sw=0.6)
    txt(c, x + w - 6, y + h - 9, label, size=6, color=lc, align="right")

def draw_boxes(c, items, x_start, by, arrows=False, bw=None):
    """Draw process boxes left to right; return list of center-X per box."""
    w = bw if bw is not None else BW
    centers = []
    bx = x_start + 6
    for i, (pid, name, st) in enumerate(items):
        process_box(c, bx, by, name, pid, st, bw=w)
        centers.append(bx + w/2)
        if arrows and i < len(items) - 1:
            arrow_h(c, bx + w, by + BH/2, bx + w + GAP + 1)
        bx += w + GAP
    return centers

# ---- Layout maths ----
# XS: content start after label
XS = M + LABEL_W + 4
BAND_W = W - XS - M          # ≈ 779.9 pt available per band

# Band heights and gaps
BH_BAND = 140
GAP_BAND = 10

# Sub-band widths (box slots = BW+GAP, minus trailing gap, plus 12 padding)
def sub_w(n, bw=BW): return n * (bw + GAP) - GAP + 12

BW2 = 55                      # schmaler für Band 2 (8 Sonderformen-Boxen)
BW3 = 50                      # schmaler für Band 3 (8 Stammdaten + 2 Reklamationen)
SPEC_W = sub_w(8, BW2)        # 8 Sonderformen boxes (inkl. EK-033)
CTRL_W = BAND_W - SPEC_W - 10
MAST_W = sub_w(8, BW3)        # 8 Stammdaten boxes (inkl. EK-032)
EOL_W  = sub_w(3, BW3)        # 3 EOL boxes
REKL_W = BAND_W - MAST_W - EOL_W - 2*10  # 2 Reklamationen boxes

# Y positions (bottom of each band)
TITLE_Y = H - M - 22
Y1 = TITLE_Y - 22 - GAP_BAND - BH_BAND
Y2 = Y1 - GAP_BAND - BH_BAND
Y3 = Y2 - GAP_BAND - BH_BAND

# Vertical box center within a band
def by_center(y): return int(y + (BH_BAND - BH) / 2)

# ---- Canvas ----
c = pdfcanvas.Canvas(OUTPUT, pagesize=landscape(A4))
c.setFillColor(colors.white)
c.rect(0, 0, W, H, fill=1, stroke=0)

# Title
rr(c, M, TITLE_Y - 4, W - 2*M, 26, C_DARK, r=4, sc=C_DARK, sw=0)
txt(c, W/2, TITLE_Y + 6,
    "Prozesslandschaft Einkauf  ·  Böning Automationstechnologie  ·  Stand: 14.05.2026",
    size=9.5, bold=True, color=colors.white)

# ---- BAND 1: Hauptfluss ----
band_label(c, M, Y1, BH_BAND, "Hauptfluss", C_FLOW)
sub_band(c, XS, Y1, BAND_W, BH_BAND, C_FLOW,
         colors.HexColor("#A9CCE3"), "Operativer Beschaffungsfluss", colors.HexColor("#1A5276"))

flow1 = [
    ("EK-001", "Bestellvorschlag generieren",          "kandidat"),
    ("EK-002", "Bedarfe verteilen",                    "beschrieben"),
    ("EK-003", "Einkaufsmenge festlegen",              "beschrieben"),
    ("EK-004", "Anfragen erstellen & versenden",       "kandidat"),
    ("EK-005", "Angebote auswerten & Lieferant wählen","kandidat"),
    ("EK-006", "Bestellung erzeugen & auslösen",       "beschrieben"),
    ("EK-008", "Auftragsbestätigung pflegen",          "beschrieben"),
]
cxs1 = draw_boxes(c, flow1, XS, by_center(Y1), arrows=True)

# ---- BAND 2: Sonderformen + Terminverfolgung ----
band_label(c, M, Y2, BH_BAND, "Steuerung", C_SPECIAL)
sub_band(c, XS, Y2, SPEC_W, BH_BAND, C_SPECIAL,
         colors.HexColor("#D4AC0D"), "Sonderformen & Bestelländerung", colors.HexColor("#7D6608"))

specials = [
    ("EK-007", "Sonder-bestellung",  "beschrieben"),
    ("EK-017", "Rahmen-bestellung",  "beschrieben"),
    ("EK-033", "Broker-Beschaffung", "beschrieben"),
    ("EK-021", "Termin vorziehen",   "beschrieben"),
    ("EK-023", "Teillieferung",      "kandidat"),
    ("EK-024", "Storno",             "kandidat"),
    ("EK-025", "Mengenerhöhung",     "kandidat"),
    ("EK-030", "Reservierungen",     "beschrieben"),
]
draw_boxes(c, specials, XS, by_center(Y2), bw=BW2)

TX = XS + SPEC_W + 10
sub_band(c, TX, Y2, CTRL_W, BH_BAND, C_CONTROL,
         colors.HexColor("#1E8449"), "Terminverfolgung & Engpass", colors.HexColor("#145A32"))

controls = [
    ("EK-009", "AB-Anmahnungen versenden",       "beschrieben"),
    ("EK-010", "Lieferanmahnungen versenden",    "beschrieben"),
    ("EK-011", "Angebots-Anmahnungen",           "beschrieben"),
    ("EK-012", "Fehlteileliste & Fehlteile-Meeting","beschrieben"),
]
draw_boxes(c, controls, TX, by_center(Y2), arrows=True, bw=BW2)

# ---- BAND 3: Stammdaten + EOL + Reklamationen ----
band_label(c, M, Y3, BH_BAND, "Stammd. & Ausn.", C_MASTER)
sub_band(c, XS, Y3, MAST_W, BH_BAND, C_MASTER,
         colors.HexColor("#7D3C98"), "Stammdaten & Konditionen", colors.HexColor("#512E5F"))

masters = [
    ("EK-014", "Hersteller-Lieferantenmatrix",     "beschrieben"),
    ("EK-015", "Angebotspreise erfassen",          "beschrieben"),
    ("EK-018", "Lieferantenbesuche",               "kandidat"),
    ("EK-020", "Lieferantenbewertung",             "kandidat"),
    ("EK-022", "Lieferant anlegen",                "beschrieben"),
    ("EK-028", "Materialkosten ermitteln",         "beschrieben"),
    ("EK-029", "Interne Auskünfte",                "beschrieben"),
    ("EK-032", "Sicherheitsbestand",               "kandidat"),
]
draw_boxes(c, masters, XS, by_center(Y3), bw=BW3)

EX = XS + MAST_W + 10
sub_band(c, EX, Y3, EOL_W, BH_BAND, C_EOL,
         colors.HexColor("#784212"), "EOL & Abkündigung", colors.HexColor("#784212"))

eol_items = [
    ("EK-019", "EOL-Erkennung & Meldung",        "beschrieben"),
    ("EK-026", "LTB-Entscheidung koordinieren",  "beschrieben"),
    ("EK-027", "LTB-Bestellung & Sperrung",      "beschrieben"),
]
draw_boxes(c, eol_items, EX, by_center(Y3), bw=BW3)

RX = EX + EOL_W + 10
sub_band(c, RX, Y3, REKL_W, BH_BAND, C_CLAIM,
         colors.HexColor("#7B241C"), "Reklamationen", colors.HexColor("#7B241C"))

draw_boxes(c, [
    ("EK-016", "Reklamation bearbeiten",   "beschrieben"),
    ("EK-031", "Rechnungsabweichung",      "beschrieben"),
], RX, by_center(Y3), bw=BW3)

# ---- Verbindungspfeile ----
# EK-006 (Band 1) → Band 2 (Terminverfolgung)
ek006_cx = int(cxs1[5])  # EK-006 center X
arrow_v(c, ek006_cx, by_center(Y1), Y2 + BH_BAND)

# Stammdaten → Hauptfluss (gestrichelt, stützend)
mast14_cx = XS + 6 + 0*(BW3+GAP) + BW3//2  # EK-014 center (jetzt Index 0)
arrow_v(c, mast14_cx, Y3 + BH_BAND, Y1, dashed=True)

# ---- Legende ----
LEG_Y = Y3 - 18
txt(c, M, LEG_Y + 8, "Status:", size=6.5, bold=True,
    color=colors.HexColor("#555555"), align="left")
lx = M + 38
for label, col in [("kandidat","kandidat"), ("beschrieben","beschrieben"), ("validiert","validiert")]:
    c.setFillColor(STATUS_DOT[col])
    c.circle(lx, LEG_Y + 9, 3.2, fill=1, stroke=0)
    txt(c, lx + 6, LEG_Y + 6, label, size=6.5,
        color=colors.HexColor("#333333"), align="left")
    lx += 60

txt(c, W - M, LEG_Y + 6,
    "L2: 6 Hauptprozesse  ·  L3: 32 Teilprozesse  ·  Stand: 14.05.2026",
    size=6.5, color=colors.HexColor("#888888"), align="right")

c.save()
print(f"PDF erstellt: {OUTPUT}")
