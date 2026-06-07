# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.lib.units import cm

OUTPUT = r"C:\Users\ziema\prozessliste\Einkauf_Hauptprozesse.pdf"
W, H = landscape(A4)
M = 22

# Farben
DARK       = colors.HexColor("#2C3E50")
C_FLOW_B   = colors.HexColor("#1A5276")
C_FLOW_L   = colors.HexColor("#D6EAF8")
C_TERM_B   = colors.HexColor("#145A32")
C_TERM_L   = colors.HexColor("#D5F5E3")
C_MAST_B   = colors.HexColor("#512E5F")
C_MAST_L   = colors.HexColor("#F5EEF8")
C_BEST_B   = colors.HexColor("#2E4053")
C_BEST_L   = colors.HexColor("#D5DBDB")
C_EOL_B    = colors.HexColor("#784212")
C_EOL_L    = colors.HexColor("#FDEBD0")
C_REKL_B   = colors.HexColor("#7B241C")
C_REKL_L   = colors.HexColor("#FADBD8")
C_ARROW    = colors.HexColor("#7F8C8D")
C_SUPPORT  = colors.HexColor("#AAB7B8")
C_L3_BG    = colors.HexColor("#FDFEFE")
C_L3_BRD   = colors.HexColor("#D5D8DC")

STATUS_COLOR = {
    "kandidat":    colors.HexColor("#F0AD4E"),
    "beschrieben": colors.HexColor("#5BC0DE"),
}

def rr(c, x, y, w, h, fill, r=6, stroke=None, sw=1.0):
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.setLineWidth(sw)
    c.roundRect(x, y, w, h, r, fill=1, stroke=1)

def txt(c, x, y, t, size=8, bold=False, color=DARK, align="center"):
    c.setFillColor(color)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    if align == "center": c.drawCentredString(x, y, t)
    elif align == "left":  c.drawString(x, y, t)
    else:                  c.drawRightString(x, y, t)

def arrow_h(c, x1, y, x2, label=None):
    c.setStrokeColor(C_ARROW)
    c.setLineWidth(1.5)
    c.line(x1, y, x2-6, y)
    c.setFillColor(C_ARROW)
    p = c.beginPath()
    p.moveTo(x2, y); p.lineTo(x2-7, y+4); p.lineTo(x2-7, y-4); p.close()
    c.drawPath(p, fill=1, stroke=0)
    if label:
        txt(c, (x1+x2)/2, y+5, label, size=5.5, color=C_ARROW)

def main_box(c, x, y, w, h, label, sublabel, bg, border, l3_list):
    # Shadow
    c.setFillColor(colors.HexColor("#DDDDDD"))
    c.setStrokeColor(colors.HexColor("#DDDDDD"))
    c.roundRect(x+3, y-3, w, h, 8, fill=1, stroke=0)
    # Main box
    rr(c, x, y, w, h, bg, r=8, stroke=border, sw=2)
    # Header bar
    rr(c, x, y+h-28, w, 28, border, r=8, stroke=border, sw=0)
    c.setFillColor(border)
    c.rect(x, y+h-28, w, 14, fill=1, stroke=0)
    txt(c, x+w/2, y+h-19, label, size=8.5, bold=True, color=colors.white)
    if sublabel:
        txt(c, x+w/2, y+h-30, sublabel, size=6, color=colors.HexColor("#BDC3C7"))

    item_h = 17
    item_w = w - 14
    ix = x + 7
    iy = y + h - 38 - item_h

    for pid, pname, pstatus in l3_list:
        if iy < y + 5:
            break
        c.setFillColor(C_L3_BG)
        c.setStrokeColor(C_L3_BRD)
        c.setLineWidth(0.4)
        c.roundRect(ix, iy, item_w, item_h-2, 3, fill=1, stroke=1)
        dot = STATUS_COLOR.get(pstatus, colors.grey)
        c.setFillColor(dot)
        c.circle(ix+5.5, iy+item_h/2-1, 2.8, fill=1, stroke=0)
        c.setFillColor(border)
        c.setFont("Helvetica-Bold", 6)
        c.drawString(ix+12, iy+4, pid)
        c.setFillColor(DARK)
        c.setFont("Helvetica", 6)
        name = pname
        max_w = item_w - 42
        while c.stringWidth(name, "Helvetica", 6) > max_w and len(name) > 10:
            name = name[:-1]
        if name != pname: name = name[:-1] + "…"
        c.drawString(ix+35, iy+4, name)
        iy -= item_h

GROUPS = [
    ("Beschaffungsfluss",       "L2 · Hauptprozess", C_FLOW_L, C_FLOW_B,
     [("EK-001","Bestellvorschlag generieren","kandidat"),
      ("EK-002","Bedarfe verteilen","beschrieben"),
      ("EK-003","Einkaufsmenge festlegen","beschrieben"),
      ("EK-004","Anfragen erstellen und versenden","kandidat"),
      ("EK-005","Angebote auswerten und Lieferant wählen","kandidat"),
      ("EK-006","Bestellung erzeugen und auslösen","beschrieben"),
      ("EK-017","Rahmenbestellung verwalten","beschrieben"),
      ("EK-007","Sonderbestellung durchführen","beschrieben"),
      ("EK-033","Broker-Beschaffung durchführen","beschrieben")]),

    ("Terminverfolgung\n& Engpass", "L2 · Hauptprozess", C_TERM_L, C_TERM_B,
     [("EK-008","Auftragsbestätigung pflegen","beschrieben"),
      ("EK-009","AB-Anmahnungen versenden","beschrieben"),
      ("EK-010","Lieferanmahnungen versenden","beschrieben"),
      ("EK-011","Angebots-Anmahnungen","beschrieben"),
      ("EK-012","Fehlteileliste und Fehlteile-Meeting","beschrieben")]),

    ("Bestelländerung\n& Steuerung", "L2 · Hauptprozess", C_BEST_L, C_BEST_B,
     [("EK-021","Liefertermin vorziehen","beschrieben"),
      ("EK-023","Teillieferung vorab abrufen","kandidat"),
      ("EK-024","Bestellposition stornieren","kandidat"),
      ("EK-025","Bestellmenge erhöhen","kandidat"),
      ("EK-030","Reservierungen verwalten","beschrieben")]),

    ("Stammdaten\n& Konditionen", "L2 · Hauptprozess", C_MAST_L, C_MAST_B,
     [("EK-014","Hersteller-Lieferantenmatrix pflegen","beschrieben"),
      ("EK-015","Angebotspreise erfassen","beschrieben"),
      ("EK-018","Lieferantenbesuche durchführen","kandidat"),
      ("EK-020","Lieferantenbewertung durchführen","kandidat"),
      ("EK-022","Neuen Lieferanten anlegen","beschrieben"),
      ("EK-028","Materialkosten ermitteln","beschrieben"),
      ("EK-029","Interne Auskünfte","beschrieben"),
      ("EK-032","Sicherheitsbestand pflegen","kandidat")]),

    ("EOL &\nAbkündigung", "L2 · Hauptprozess", C_EOL_L, C_EOL_B,
     [("EK-019","EOL-Erkennung und Meldung","beschrieben"),
      ("EK-026","LTB-Entscheidung koordinieren","beschrieben"),
      ("EK-027","LTB-Bestellung und Artikelsperrung","beschrieben")]),

    ("Reklamationen\n& Sonderfälle", "L2 · Hauptprozess", C_REKL_L, C_REKL_B,
     [("EK-016","Reklamation bearbeiten","beschrieben"),
      ("EK-031","Rechnungsabweichung klären","beschrieben")]),
]

c = pdfcanvas.Canvas(OUTPUT, pagesize=landscape(A4))
c.setFillColor(colors.white)
c.rect(0, 0, W, H, fill=1, stroke=0)

# ---- Title bar ----
rr(c, M, H-M-24, W-2*M, 24, DARK, r=4, stroke=DARK, sw=0)
txt(c, W/2, H-M-15, "Prozesslandschaft Einkauf – Hauptprozesse (L2)",
    size=11, bold=True, color=colors.white)

L1_Y = H - M - 24 - 18
txt(c, M+2, L1_Y+4, "L1: Einkauf", size=7.5, bold=True,
    color=colors.HexColor("#555555"), align="left")

# ---- Layout: 3 × 2 (3 Spalten, 2 Zeilen) ----
CONTENT_Y_TOP = L1_Y - 4
CONTENT_H = CONTENT_Y_TOP - M - 20
ROW_H = (CONTENT_H - 10) / 2
GAP = 10

BW = (W - 2*M - 2*GAP) / 3
BH = ROW_H - 8
Y_TOP = CONTENT_Y_TOP - ROW_H
Y_BOT = M + 20

X1 = M
X2 = M + BW + GAP
X3 = M + 2*(BW + GAP)

# Obere Reihe
main_box(c, X1, Y_TOP, BW, BH, "Beschaffungsfluss",       "L2 · Hauptprozess", C_FLOW_L, C_FLOW_B, GROUPS[0][4])
main_box(c, X2, Y_TOP, BW, BH, "Terminverfolgung & Engpass","L2 · Hauptprozess", C_TERM_L, C_TERM_B, GROUPS[1][4])
main_box(c, X3, Y_TOP, BW, BH, "Bestelländerung & Steuerung","L2 · Hauptprozess", C_BEST_L, C_BEST_B, GROUPS[2][4])

# Untere Reihe
main_box(c, X1, Y_BOT, BW, BH, "Stammdaten & Konditionen","L2 · Hauptprozess", C_MAST_L, C_MAST_B, GROUPS[3][4])
main_box(c, X2, Y_BOT, BW, BH, "EOL & Abkündigung",        "L2 · Hauptprozess", C_EOL_L,  C_EOL_B,  GROUPS[4][4])
main_box(c, X3, Y_BOT, BW, BH, "Reklamationen & Sonderfälle","L2 · Hauptprozess", C_REKL_L, C_REKL_B, GROUPS[5][4])

# ---- Pfeile ----
arrow_h(c, X1+BW, Y_TOP+BH/2, X2)
arrow_h(c, X2+BW, Y_TOP+BH/2, X3)

# Stammdaten unterstützt Beschaffungsfluss (gestrichelt)
mx = X1 + BW*0.3
c.setStrokeColor(C_SUPPORT)
c.setLineWidth(1.0)
c.setDash([4, 3])
c.line(mx, Y_BOT+BH, mx, Y_TOP+6)
c.setDash([])
c.setFillColor(C_SUPPORT)
p = c.beginPath()
p.moveTo(mx, Y_TOP); p.lineTo(mx-4, Y_TOP+7); p.lineTo(mx+4, Y_TOP+7); p.close()
c.drawPath(p, fill=1, stroke=0)
txt(c, mx+4, (Y_BOT+BH+Y_TOP)/2, "unterstützt", size=5.5, color=C_SUPPORT, align="left")

# ---- Legende ----
LEG_Y = M + 2
txt(c, M, LEG_Y+8, "Status:", size=6.5, bold=True,
    color=colors.HexColor("#555555"), align="left")
lx = M + 38
for label, col in [("kandidat", "kandidat"), ("beschrieben", "beschrieben")]:
    c.setFillColor(STATUS_COLOR[col])
    c.circle(lx, LEG_Y+8, 3.5, fill=1, stroke=0)
    txt(c, lx+6, LEG_Y+5, label, size=6.5,
        color=colors.HexColor("#333333"), align="left")
    lx += 62

txt(c, W-M, LEG_Y+5,
    "L1: Einkauf  ·  L2: 6 Hauptprozesse  ·  L3: 32 Teilprozesse",
    size=6.5, color=colors.HexColor("#888888"), align="right")

c.save()
print(f"PDF erstellt: {OUTPUT}")
