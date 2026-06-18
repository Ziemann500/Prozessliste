#!/usr/bin/env python3
from __future__ import annotations

import argparse
import math
import xml.etree.ElementTree as ET
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


NS = {"bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL"}


def q(tag: str) -> str:
    return "{" + NS["bpmn"] + "}" + tag


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def wrap(text: str, width: float, font: str = "Helvetica", size: int = 8) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        candidate = word if not cur else cur + " " + word
        if stringWidth(candidate, font, size) <= width:
            cur = candidate
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center_text(c: canvas.Canvas, text: str, x: float, y: float, w: float, h: float, size: int = 8, bold: bool = False):
    font = "Helvetica-Bold" if bold else "Helvetica"
    lines = wrap(text, w - 8, font, size)
    line_h = size + 2
    start_y = y + h / 2 + (len(lines) - 1) * line_h / 2 - size / 3
    c.setFont(font, size)
    c.setFillColor(colors.black)
    for idx, line in enumerate(lines):
        c.drawCentredString(x + w / 2, start_y - idx * line_h, line)


def parse_xml(path: Path):
    root = ET.parse(path).getroot()
    process = root.find(q("process"))
    if process is None:
        raise SystemExit("Keine bpmn:process-Struktur gefunden.")

    node_names: dict[str, str] = {}
    node_types: dict[str, str] = {}
    flow_labels: dict[str, str] = {}
    flows: list[tuple[str, str, str]] = []
    lanes: dict[str, list[str]] = {}

    lane_set = process.find(q("laneSet"))
    if lane_set is not None:
        for lane in lane_set.findall(q("lane")):
            name = lane.attrib.get("name", lane.attrib.get("id", "Lane"))
            lanes[name] = [ref.text or "" for ref in lane.findall(q("flowNodeRef"))]

    for child in process:
        tag = local_name(child.tag)
        eid = child.attrib.get("id")
        if not eid:
            continue
        if tag == "sequenceFlow":
            source = child.attrib["sourceRef"]
            target = child.attrib["targetRef"]
            flows.append((eid, source, target))
            flow_labels[eid] = child.attrib.get("name", "")
        elif tag not in {"laneSet"}:
            node_names[eid] = child.attrib.get("name", eid)
            node_types[eid] = tag

    return process.attrib.get("name", path.stem), node_names, node_types, flow_labels, flows, lanes


def arrow(c: canvas.Canvas, pts: list[tuple[float, float]], label: str = ""):
    c.setStrokeColor(colors.black)
    c.setLineWidth(1)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        c.line(x1, y1, x2, y2)
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    angle = math.atan2(y2 - y1, x2 - x1)
    head = 5
    for delta in (math.pi * 0.82, -math.pi * 0.82):
        c.line(x2, y2, x2 + head * math.cos(angle + delta), y2 + head * math.sin(angle + delta))
    if label:
        mx = (pts[0][0] + pts[-1][0]) / 2
        my = (pts[0][1] + pts[-1][1]) / 2
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(colors.black)
        c.drawString(mx + 3, my + 4, label)


def draw_task(c: canvas.Canvas, x: float, y: float, w: float, h: float, text: str, typ: str):
    fill = {
        "serviceTask": "#eef7ee",
        "businessRuleTask": "#fff4d8",
        "sendTask": "#e8f4ff",
        "userTask": "#ffffff",
        "manualTask": "#fff0f0",
    }.get(typ, "#ffffff")
    c.setFillColor(colors.HexColor(fill))
    c.setStrokeColor(colors.black)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)
    center_text(c, text, x, y, w, h, size=8)


def draw_event(c: canvas.Canvas, x: float, y: float, r: float, text: str, end: bool = False):
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(2 if end else 1)
    c.circle(x, y, r, stroke=1, fill=1)
    c.setLineWidth(1)
    center_text(c, text, x - 38, y - 34, 76, 24, size=7)


def draw_gateway(c: canvas.Canvas, x: float, y: float, s: float, text: str):
    p = c.beginPath()
    p.moveTo(x, y + s / 2)
    p.lineTo(x + s / 2, y)
    p.lineTo(x, y - s / 2)
    p.lineTo(x - s / 2, y)
    p.close()
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.drawPath(p, stroke=1, fill=1)
    center_text(c, "X", x - s / 2, y - s / 2, s, s, size=12, bold=True)
    center_text(c, text, x - 45, y - s / 2 - 25, 90, 18, size=7)


def render(source: Path, out: Path):
    process_name, names, types, labels, _flows, _lanes = parse_xml(source)

    page_w, page_h = landscape(A3)
    c = canvas.Canvas(str(out), pagesize=landscape(A3))
    c.setTitle(process_name + " - lesbares BPMN")

    margin = 14 * mm
    top = page_h - 26 * mm
    lane_h = 55 * mm
    lane_w = page_w - 2 * margin
    lane_titles = [
        "Materialwirtschaft",
        "Einkaufsleiter / Leiter Projektierung",
        "ERP-Verantwortlicher",
    ]

    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 14 * mm, "MW-001 Planungslauf durchfuehren - BPMN aus XML")
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 19 * mm, "Lesbares Layout aus der erzeugten BPMN-XML | fachliche Pruefung weiterhin offen")

    lane_y: dict[str, float] = {}
    for idx, title in enumerate(lane_titles):
        y = top - (idx + 1) * lane_h
        lane_y[title] = y
        c.setFillColor(colors.HexColor("#f7f9fc") if idx == 0 else colors.white)
        c.setStrokeColor(colors.HexColor("#8a94a6"))
        c.rect(margin, y, lane_w, lane_h, stroke=1, fill=1)
        header_w = 38 * mm
        c.setFillColor(colors.HexColor("#e9eef5"))
        c.rect(margin, y, header_w, lane_h, stroke=1, fill=1)
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.HexColor("#4b5563"))
        c.drawString(margin + 3 * mm, y + lane_h - 10, "Verantwortlich:")
        center_text(c, title, margin + 2 * mm, y + 6 * mm, header_w - 4 * mm, lane_h - 16 * mm, size=8, bold=True)

    y_sys = lane_y["Materialwirtschaft"] + 31 * mm
    y_ctrl = lane_y["Einkaufsleiter / Leiter Projektierung"] + 30 * mm
    y_erp = lane_y["ERP-Verantwortlicher"] + 30 * mm
    x0 = margin + 26 * mm
    step = 33 * mm
    task_w = 29 * mm
    task_h = 18 * mm

    pos = {
        "start": (x0, y_sys),
        "t1": (x0 + step, y_sys - task_h / 2, task_w, task_h),
        "t2": (x0 + 2 * step, y_sys - task_h / 2, task_w, task_h),
        "t3": (x0 + 3 * step, y_sys - task_h / 2, task_w, task_h),
        "gw1": (x0 + 4 * step + 5 * mm, y_sys),
        "t4": (x0 + 5 * step, y_sys - task_h / 2, task_w, task_h),
        "t5": (x0 + 6 * step, y_sys - task_h / 2, task_w, task_h),
        "end_ok": (x0 + 7 * step + 4 * mm, y_sys),
        "t6": (x0 + 4 * step, y_ctrl - task_h / 2, task_w, task_h),
        "t7": (x0 + 5 * step, y_ctrl - task_h / 2, task_w, task_h),
        "t8": (x0 + 5 * step, y_erp - task_h / 2, task_w, task_h),
        "end_error": (x0 + 6 * step + 2 * mm, y_erp),
    }

    # Draw nodes.
    draw_event(c, *pos["start"], 5 * mm, names.get("start", "Start"))
    for node in ["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8"]:
        x, y, w, h = pos[node]
        draw_task(c, x, y, w, h, names.get(node, node), types.get(node, "task"))
    draw_gateway(c, *pos["gw1"], 14 * mm, names.get("gw1", "Gateway"))
    draw_event(c, *pos["end_ok"], 5 * mm, names.get("end_ok", "Ende"), end=True)
    draw_event(c, *pos["end_error"], 5 * mm, names.get("end_error", "Ende"), end=True)

    def rc(node: str):
        x, y, w, h = pos[node]
        return x, y, w, h

    def right(node: str):
        x, y, w, h = rc(node)
        return x + w, y + h / 2

    def left(node: str):
        x, y, _w, h = rc(node)
        return x, y + h / 2

    def event_r(node: str):
        x, y = pos[node]
        return x + 5 * mm, y

    def event_l(node: str):
        x, y = pos[node]
        return x - 5 * mm, y

    gwx, gwy = pos["gw1"]
    gw_r = (gwx + 7 * mm, gwy)
    gw_b = (gwx, gwy - 7 * mm)

    arrow(c, [event_r("start"), left("t1")])
    arrow(c, [right("t1"), left("t2")])
    arrow(c, [right("t2"), left("t3")])
    arrow(c, [right("t3"), (gwx - 7 * mm, gwy)])
    arrow(c, [gw_r, left("t4")], labels.get("f5", "ja"))
    arrow(c, [right("t4"), left("t5")])
    arrow(c, [right("t5"), event_l("end_ok")])

    t6_left = left("t6")
    arrow(c, [gw_b, (gwx, y_ctrl + 12 * mm), (t6_left[0], y_ctrl + 12 * mm), t6_left], labels.get("f8", "nein"))
    arrow(c, [right("t6"), left("t7")])
    t7_right = right("t7")
    t8_left = left("t8")
    arrow(c, [t7_right, (t7_right[0] + 10 * mm, t7_right[1]), (t7_right[0] + 10 * mm, t8_left[1]), t8_left])
    arrow(c, [right("t8"), event_l("end_error")])

    # Data note.
    note_x = margin + 44 * mm
    note_y = lane_y["Materialwirtschaft"] + 7 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.setStrokeColor(colors.HexColor("#b0b7c3"))
    c.roundRect(note_x, note_y, 155 * mm, 12 * mm, 3, stroke=1, fill=1)
    center_text(
        c,
        "Inputs: Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, Bestellungen, Lagerbestand, Wiederbeschaffungszeiten, Preisdatenbank",
        note_x,
        note_y,
        155 * mm,
        12 * mm,
        size=7,
    )

    c.setFont("Helvetica", 7)
    c.setFillColor(colors.HexColor("#4b5563"))
    c.drawString(margin, 12 * mm, f"Quelle: {source.as_posix()} | Layout bewusst bereinigt, XML-Inhalt unveraendert.")

    out.parent.mkdir(parents=True, exist_ok=True)
    c.showPage()
    c.save()
    print(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render MW-001 BPMN XML as a clean human-readable PDF.")
    parser.add_argument("source")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    render(Path(args.source), Path(args.out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
