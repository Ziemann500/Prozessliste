from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


OUT = "reports/projektvorgehensweise-prozessliste.pdf"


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


def centered_text(c, text, x, y, w, h, size=8, font="Helvetica", color=colors.black):
    lines = wrap(text, w - 8, font, size)
    line_h = size + 2
    start_y = y + h / 2 + (len(lines) - 1) * line_h / 2 - size / 3
    c.setFont(font, size)
    c.setFillColor(color)
    for idx, line in enumerate(lines):
        c.drawCentredString(x + w / 2, start_y - idx * line_h, line)


def box(c, x, y, w, h, title, subtitle=None, fill="#ffffff", stroke="#333333"):
    c.setFillColor(colors.HexColor(fill))
    c.setStrokeColor(colors.HexColor(stroke))
    c.roundRect(x, y, w, h, 4, stroke=1, fill=1)
    if subtitle:
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(colors.black)
        c.drawCentredString(x + w / 2, y + h - 8, title)
        centered_text(c, subtitle, x + 3, y + 4, w - 6, h - 15, size=7)
    else:
        centered_text(c, title, x, y, w, h, size=8, font="Helvetica-Bold")


def arrow(c, x1, y1, x2, y2, label=None):
    c.setStrokeColor(colors.black)
    c.line(x1, y1, x2, y2)
    import math

    angle = math.atan2(y2 - y1, x2 - x1)
    head = 5
    for delta in (math.pi * 0.82, -math.pi * 0.82):
        c.line(x2, y2, x2 + head * math.cos(angle + delta), y2 + head * math.sin(angle + delta))
    if label:
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.black)
        c.drawCentredString((x1 + x2) / 2, (y1 + y2) / 2 + 4, label)


def phase_label(c, text, x, y, w):
    c.setFillColor(colors.HexColor("#1f2933"))
    c.rect(x, y, w, 8 * mm, stroke=0, fill=1)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(colors.white)
    c.drawCentredString(x + w / 2, y + 2.6 * mm, text)


def main():
    c = canvas.Canvas(OUT, pagesize=landscape(A4))
    width, height = landscape(A4)
    c.setTitle("Projektvorgehensweise Prozessliste")

    c.setFont("Helvetica-Bold", 15)
    c.setFillColor(colors.black)
    c.drawString(14 * mm, height - 14 * mm, "Projektvorgehensweise Prozessliste")
    c.setFont("Helvetica", 8)
    c.drawString(
        14 * mm,
        height - 19 * mm,
        "Stand: 2026-06-13 | Ziel: erst vollstaendige Prozessinventur, danach Prozessdefinition, Regeln und BPMN/XML",
    )

    left = 12 * mm
    top = height - 33 * mm
    phase_w = (width - 24 * mm) / 3
    phase_h = 122 * mm

    for idx, title in enumerate(("1. Prozessinventur", "2. Definition vorbereiten", "3. Modellierung nach Freigabe")):
        x = left + idx * phase_w
        c.setStrokeColor(colors.HexColor("#9aa5b1"))
        c.setFillColor(colors.HexColor("#f8fafc"))
        c.rect(x, top - phase_h, phase_w, phase_h, stroke=1, fill=1)
        phase_label(c, title, x, top - 8 * mm, phase_w)

    y1 = top - 27 * mm
    h = 18 * mm
    w = 52 * mm
    gap_y = 25 * mm

    b1 = (left + 8 * mm, y1, w, h)
    b2 = (left + 8 * mm, y1 - gap_y, w, h)
    b3 = (left + 8 * mm, y1 - 2 * gap_y, w, h)
    b4 = (left + 8 * mm, y1 - 3 * gap_y, w, h)

    box(c, *b1, "Inventurliste", "Prozesskandidaten sammeln: Einkauf, Lager, Materialwirtschaft", fill="#e8f4ff")
    box(c, *b2, "Abgrenzen", "Trigger, Zweck, Output, Rolle, Vorprozess und Folgeprozess klaeren", fill="#ffffff")
    box(c, *b3, "MD-Dateien", "Je Prozess eine Markdown-Datei mit Pflichtfeldern", fill="#ffffff")
    box(c, *b4, "Lueckenjagd", "Pflichtcluster, Ausnahmen, Stammdaten, Freigaben, Kontrollen pruefen", fill="#fff8e6")

    arrow(c, b1[0] + w / 2, b1[1], b2[0] + w / 2, b2[1] + h)
    arrow(c, b2[0] + w / 2, b2[1], b3[0] + w / 2, b3[1] + h)
    arrow(c, b3[0] + w / 2, b3[1], b4[0] + w / 2, b4[1] + h)

    x2 = left + phase_w + 8 * mm
    c1 = (x2, y1, w, h)
    c2 = (x2, y1 - gap_y, w, h)
    c3 = (x2, y1 - 2 * gap_y, w, h)
    c4 = (x2, y1 - 3 * gap_y, w, h)

    box(c, *c1, "Status sichern", "Index, inventur_status.json, fortschritt.md und Glossar aktualisieren", fill="#eef7ee")
    box(c, *c2, "Abschlusscheck", "8 Pflichtcluster, harte Kriterien, offene kritische Luecken", fill="#fff8e6")
    box(c, *c3, "Freigabe-Gate", "Thomas entscheidet, ob Transformation gestartet wird", fill="#ffecec")
    box(c, *c4, "Prozessdefinition", "Aktivitaeten, Entscheidungen, Rollen, Ausnahmen sauber strukturieren", fill="#ffffff")

    arrow(c, b4[0] + w, b4[1] + h / 2, c1[0], c1[1] + h / 2, "speichern")
    arrow(c, c1[0] + w / 2, c1[1], c2[0] + w / 2, c2[1] + h)
    arrow(c, c2[0] + w / 2, c2[1], c3[0] + w / 2, c3[1] + h)
    arrow(c, c3[0] + w / 2, c3[1], c4[0] + w / 2, c4[1] + h, "nach Freigabe")

    x3 = left + 2 * phase_w + 8 * mm
    d1 = (x3, y1, w, h)
    d2 = (x3, y1 - gap_y, w, h)
    d3 = (x3, y1 - 2 * gap_y, w, h)
    d4 = (x3, y1 - 3 * gap_y, w, h)

    box(c, *d1, "Regeln trennen", "Berechnungen, Freigaben und Sonderlogiken in Regeldateien", fill="#ffffff")
    box(c, *d2, "BPMN ableiten", "Start, Ende, Aktivitaeten, Gateways, Rollen und Uebergaben", fill="#ffffff")
    box(c, *d3, "XML erzeugen", "Importierbare BPMN-Datei aus validierter Prozessdefinition", fill="#e8f4ff")
    box(c, *d4, "Validieren", "Diagramm fachlich pruefen und ggf. nachschaerfen", fill="#eef7ee")

    arrow(c, c4[0] + w, c4[1] + h / 2, d1[0], d1[1] + h / 2)
    arrow(c, d1[0] + w / 2, d1[1], d2[0] + w / 2, d2[1] + h)
    arrow(c, d2[0] + w / 2, d2[1], d3[0] + w / 2, d3[1] + h)
    arrow(c, d3[0] + w / 2, d3[1], d4[0] + w / 2, d4[1] + h)

    note_y = 12 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.setStrokeColor(colors.HexColor("#9aa5b1"))
    c.roundRect(14 * mm, note_y, width - 28 * mm, 13 * mm, 3, stroke=1, fill=1)
    c.setFont("Helvetica", 8)
    c.setFillColor(colors.black)
    c.drawString(
        18 * mm,
        note_y + 8 * mm,
        "Wichtig: Die Inventur-MD ist die fachliche Quelle. BPMN/XML wird erst belastbar, wenn die Prozessdefinition je Prozess ausgefuellt und validiert ist.",
    )
    c.drawString(
        18 * mm,
        note_y + 4 * mm,
        "Aktueller Stand: Einkauf teilfreigegeben, Lager noch nicht gestartet, BPMN-Phase noch nicht final validiert.",
    )

    c.showPage()
    c.save()
    print(OUT)


if __name__ == "__main__":
    main()
