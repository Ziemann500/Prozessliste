from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


OUT = "prozessinventur/bpmn/zeichnungen/MW-001-planungslauf-bpmn.pdf"


def wrap(text, max_width, font="Helvetica", size=8):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if stringWidth(candidate, font, size) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_center(c, text, x, y, w, h, size=8, font="Helvetica"):
    lines = wrap(text, w - 8, font, size)
    line_h = size + 2
    start_y = y + h / 2 + (len(lines) - 1) * line_h / 2 - size / 3
    c.setFont(font, size)
    c.setFillColor(colors.black)
    for i, line in enumerate(lines):
        c.drawCentredString(x + w / 2, start_y - i * line_h, line)


def task(c, x, y, w, h, text, fill=colors.white):
    c.setFillColor(fill)
    c.setStrokeColor(colors.black)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)
    text_center(c, text, x, y, w, h)


def event(c, x, y, r, text, end=False):
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(2 if end else 1)
    c.circle(x, y, r, stroke=1, fill=1)
    c.setLineWidth(1)
    text_center(c, text, x - 35, y - 38, 70, 22, size=7)


def gateway(c, x, y, size, text):
    pts = [(x, y + size / 2), (x + size / 2, y), (x, y - size / 2), (x - size / 2, y)]
    p = c.beginPath()
    p.moveTo(*pts[0])
    for px, py in pts[1:]:
        p.lineTo(px, py)
    p.close()
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.drawPath(p, stroke=1, fill=1)
    text_center(c, text, x - size / 2, y - size / 2, size, size, size=7)


def arrow(c, x1, y1, x2, y2, label=None):
    c.setStrokeColor(colors.black)
    c.line(x1, y1, x2, y2)
    # arrow head
    import math

    ang = math.atan2(y2 - y1, x2 - x1)
    ah = 6
    a1 = ang + math.pi * 0.82
    a2 = ang - math.pi * 0.82
    c.line(x2, y2, x2 + ah * math.cos(a1), y2 + ah * math.sin(a1))
    c.line(x2, y2, x2 + ah * math.cos(a2), y2 + ah * math.sin(a2))
    if label:
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.black)
        c.drawString((x1 + x2) / 2 + 2, (y1 + y2) / 2 + 3, label)


def data_box(c, x, y, w, h, text):
    c.setFillColor(colors.HexColor("#f8f8f8"))
    c.setStrokeColor(colors.HexColor("#555555"))
    c.rect(x, y, w, h, stroke=1, fill=1)
    text_center(c, text, x, y, w, h, size=7)


def main():
    c = canvas.Canvas(OUT, pagesize=landscape(A4))
    width, height = landscape(A4)

    c.setTitle("MW-001 Planungslauf durchfuehren - BPMN")
    c.setFont("Helvetica-Bold", 14)
    c.drawString(15 * mm, height - 14 * mm, "MW-001 Planungslauf durchfuehren - BPMN")
    c.setFont("Helvetica", 8)
    c.drawString(15 * mm, height - 19 * mm, "Stand: 2026-06-13 | Berechnungslogik: Regelverweis auf spaetere Regeldatenbank")

    left = 12 * mm
    top = height - 28 * mm
    lane_h = 42 * mm
    lane_w = width - 24 * mm
    lane_names = ["System / Materialwirtschaft", "Materialwirtschaft / Kontrolle", "ERP-Verantwortlicher"]

    for idx, name in enumerate(lane_names):
        y = top - (idx + 1) * lane_h
        c.setFillColor(colors.HexColor("#f3f6fb") if idx == 0 else colors.white)
        c.setStrokeColor(colors.HexColor("#777777"))
        c.rect(left, y, lane_w, lane_h, stroke=1, fill=1)
        c.setFont("Helvetica-Bold", 8)
        c.saveState()
        c.translate(left + 6, y + lane_h / 2)
        c.rotate(90)
        c.drawCentredString(0, 0, name)
        c.restoreState()

    # Coordinates
    y_sys = top - lane_h + 23 * mm
    y_ctrl = top - 2 * lane_h + 23 * mm
    y_erp = top - 3 * lane_h + 23 * mm

    start_x = left + 22 * mm
    event(c, start_x, y_sys, 6 * mm, "Nachtlauf startet")

    t1 = (left + 38 * mm, y_sys - 10 * mm, 29 * mm, 20 * mm)
    task(c, *t1, "Planungslauf automatisch starten", fill=colors.HexColor("#eef7ee"))

    t2 = (left + 74 * mm, y_sys - 12 * mm, 40 * mm, 24 * mm)
    task(c, *t2, "Inputs auswerten: VA, FA, Sicherheitsbestand, Bestellungen, Lagerbestand, WBZ, Preisdatenbank")

    t3 = (left + 122 * mm, y_sys - 12 * mm, 36 * mm, 24 * mm)
    task(c, *t3, "Bedarf stueckgenau berechnen (Regeldatenbank)")

    gw_x = left + 176 * mm
    gateway(c, gw_x, y_sys, 18 * mm, "Lauf erfolgreich?")

    t4 = (left + 196 * mm, y_sys - 12 * mm, 38 * mm, 24 * mm)
    task(c, *t4, "Bedarfsspalten 0M bis 6M und Allzeitbedarf bereitstellen")

    t5 = (left + 240 * mm, y_sys - 10 * mm, 28 * mm, 20 * mm)
    task(c, *t5, "Output an EK-001 uebergeben", fill=colors.HexColor("#fff8e8"))

    end_x = left + 280 * mm
    event(c, end_x, y_sys, 6 * mm, "Bedarfsergebnis bereit", end=True)

    t6 = (left + 194 * mm, y_ctrl - 10 * mm, 42 * mm, 20 * mm)
    task(c, *t6, "Laufstatus im ERP-Fenster kontrollieren", fill=colors.HexColor("#eef3ff"))

    t7 = (left + 194 * mm, y_erp - 10 * mm, 42 * mm, 20 * mm)
    task(c, *t7, "Stoerung klaeren / Wiederanlauf", fill=colors.HexColor("#fff0f0"))

    end_err_x = left + 258 * mm
    event(c, end_err_x, y_erp, 6 * mm, "Stoerung eskaliert", end=True)

    # Main arrows
    arrow(c, start_x + 6 * mm, y_sys, t1[0], y_sys)
    arrow(c, t1[0] + t1[2], y_sys, t2[0], y_sys)
    arrow(c, t2[0] + t2[2], y_sys, t3[0], y_sys)
    arrow(c, t3[0] + t3[2], y_sys, gw_x - 9 * mm, y_sys)
    arrow(c, gw_x + 9 * mm, y_sys, t4[0], y_sys, "ja")
    arrow(c, t4[0] + t4[2], y_sys, t5[0], y_sys)
    arrow(c, t5[0] + t5[2], y_sys, end_x - 6 * mm, y_sys)

    # Error/control paths
    arrow(c, gw_x, y_sys - 9 * mm, t6[0] + t6[2] / 2, t6[1] + t6[3], "nein / Kontrolle")
    arrow(c, t6[0] + t6[2] / 2, t6[1], t7[0] + t7[2] / 2, t7[1] + t7[3])
    arrow(c, t7[0] + t7[2], y_erp, end_err_x - 6 * mm, y_erp)

    # Data inputs box
    data_box(
        c,
        left + 83 * mm,
        top - lane_h + 3 * mm,
        96 * mm,
        10 * mm,
        "Datenobjekte: Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, Bestellungen, Lagerbestand, Wiederbeschaffungszeiten, Preisdatenbank",
    )
    c.setStrokeColor(colors.HexColor("#777777"))
    c.setDash(2, 2)
    c.line(left + 130 * mm, top - lane_h + 13 * mm, t2[0] + t2[2] / 2, t2[1])
    c.setDash()

    c.setFont("Helvetica", 7)
    c.setFillColor(colors.HexColor("#555555"))
    c.drawString(15 * mm, 10 * mm, "Hinweis: Die detaillierte Berechnungslogik wird nicht im Prozess modelliert, sondern spaeter in der Regeldatenbank definiert.")

    c.showPage()
    c.save()
    print(OUT)


if __name__ == "__main__":
    main()
