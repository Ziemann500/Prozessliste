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
    lines: list[str] = []
    cur = ""
    for word in text.split():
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
    names: dict[str, str] = {}
    types: dict[str, str] = {}
    labels: dict[str, str] = {}
    for child in process:
        tag = local_name(child.tag)
        eid = child.attrib.get("id")
        if not eid:
            continue
        if tag == "sequenceFlow":
            labels[eid] = child.attrib.get("name", "")
        elif tag != "laneSet":
            names[eid] = child.attrib.get("name", eid)
            types[eid] = tag
    return process.attrib.get("name", path.stem), names, types, labels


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
        "businessRuleTask": "#fff4d8",
        "manualTask": "#fff0f0",
        "userTask": "#ffffff",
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
    center_text(c, text, x - 42, y - 36, 84, 26, size=7)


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
    process_name, names, types, labels = parse_xml(source)
    page_w, page_h = landscape(A3)
    c = canvas.Canvas(str(out), pagesize=landscape(A3))
    c.setTitle(process_name + " - lesbares BPMN")

    margin = 14 * mm
    top = page_h - 32 * mm
    lane_w = page_w - 2 * margin
    header_w = 42 * mm
    lane_h = 58 * mm

    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 14 * mm, "EK-003 Einkaufsmenge festlegen")
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 19 * mm, "Lesbares Layout aus anzeigeunabhaengiger BPMN-Modell-XML | fachliche Pruefung offen")

    y_eink = top - lane_h
    y_leiter = y_eink - lane_h
    for y_lane, lane_name, fill in [
        (y_eink, "Einkaeufer", "#f7f9fc"),
        (y_leiter, "Einkaufsleiter", "#fbfcf7"),
    ]:
        c.setFillColor(colors.HexColor(fill))
        c.setStrokeColor(colors.HexColor("#8a94a6"))
        c.rect(margin, y_lane, lane_w, lane_h, stroke=1, fill=1)
        c.setFillColor(colors.HexColor("#e9eef5"))
        c.rect(margin, y_lane, header_w, lane_h, stroke=1, fill=1)
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.HexColor("#4b5563"))
        c.drawString(margin + 3 * mm, y_lane + lane_h - 10, "Verantwortlich:")
        center_text(c, lane_name, margin + 2 * mm, y_lane + 8 * mm, header_w - 4 * mm, lane_h - 16 * mm, size=8, bold=True)

    y = y_eink + 36 * mm
    x0 = margin + 52 * mm
    step = 29 * mm
    task_w = 26 * mm
    task_h = 16 * mm
    gw_s = 12 * mm
    pos = {
        "start": (x0, y),
        "t1": (x0 + step, y - task_h / 2, task_w, task_h),
        "t2": (x0 + 2 * step, y - task_h / 2, task_w, task_h),
        "t3": (x0 + 3 * step, y - task_h / 2, task_w, task_h),
        "gw1": (x0 + 4 * step + 2 * mm, y),
        "t5": (x0 + 5 * step, y + 13 * mm, task_w, task_h),
        "t4": (x0 + 6 * step, y - task_h / 2, task_w, task_h),
        "gw2": (x0 + 7 * step + 2 * mm, y),
        "t6": (x0 + 8 * step, y + 13 * mm, task_w, task_h),
        "gw3": (x0 + 9 * step + 2 * mm, y),
        "end_ok": (x0 + 10 * step + 5 * mm, y),
        "t7": (x0 + 9 * step, y_leiter + 23 * mm, task_w, task_h),
    }

    draw_event(c, *pos["start"], 5 * mm, names.get("start", "Start"))
    for node in ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]:
        x, yy, w, h = pos[node]
        draw_task(c, x, yy, w, h, names.get(node, node), types.get(node, "task"))
    for node in ["gw1", "gw2", "gw3"]:
        draw_gateway(c, *pos[node], gw_s, names.get(node, "Gateway"))
    draw_event(c, *pos["end_ok"], 5 * mm, names.get("end_ok", "Ende"), end=True)

    def right(node: str):
        x, yy, w, h = pos[node]
        return x + w, yy + h / 2

    def left(node: str):
        x, yy, _w, h = pos[node]
        return x, yy + h / 2

    def event_r(node: str):
        x, yy = pos[node]
        return x + 5 * mm, yy

    def event_l(node: str):
        x, yy = pos[node]
        return x - 5 * mm, yy

    arrow(c, [event_r("start"), left("t1")])
    arrow(c, [right("t1"), left("t2")])
    arrow(c, [right("t2"), left("t3")])
    arrow(c, [right("t3"), (pos["gw1"][0] - gw_s / 2, pos["gw1"][1])])
    arrow(c, [(pos["gw1"][0] + gw_s / 2, pos["gw1"][1]), left("t4")], labels.get("f7", "nein"))
    arrow(c, [(pos["gw1"][0], pos["gw1"][1] + gw_s / 2), (pos["gw1"][0], pos["t5"][1] + task_h / 2), left("t5")], labels.get("f5", "ja"))
    arrow(c, [right("t5"), (pos["t4"][0], pos["t5"][1] + task_h / 2), left("t4")])
    arrow(c, [right("t4"), (pos["gw2"][0] - gw_s / 2, pos["gw2"][1])])
    arrow(c, [(pos["gw2"][0] + gw_s / 2, pos["gw2"][1]), (pos["gw3"][0] - gw_s / 2, pos["gw3"][1])], labels.get("f11", "nein"))
    arrow(c, [(pos["gw2"][0], pos["gw2"][1] + gw_s / 2), (pos["gw2"][0], pos["t6"][1] + task_h / 2), left("t6")], labels.get("f9", "ja"))
    arrow(c, [right("t6"), (pos["gw3"][0] - gw_s / 2, pos["t6"][1] + task_h / 2), (pos["gw3"][0] - gw_s / 2, pos["gw3"][1])])
    arrow(c, [(pos["gw3"][0] + gw_s / 2, pos["gw3"][1]), event_l("end_ok")], labels.get("f14", "nein"))
    arrow(c, [(pos["gw3"][0], pos["gw3"][1] - gw_s / 2), (pos["gw3"][0], pos["t7"][1] + task_h / 2), left("t7")], labels.get("f12", "ja"))
    arrow(c, [right("t7"), (pos["end_ok"][0] - 5 * mm, pos["t7"][1] + task_h / 2), event_l("end_ok")])

    note_x = margin + 52 * mm
    note_y = y_leiter + 5 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.setStrokeColor(colors.HexColor("#b0b7c3"))
    c.roundRect(note_x, note_y, 175 * mm, 11 * mm, 3, stroke=1, fill=1)
    center_text(c, "Offen: Terminaufteilungsregel, fehlende Preiszeile, fehlende/falsche VPE oder MOQ und Kriterien fuer Rueckfrage an Einkaufsleiter.", note_x, note_y, 175 * mm, 11 * mm, size=7)

    c.setFont("Helvetica", 7)
    c.setFillColor(colors.HexColor("#4b5563"))
    c.drawString(margin, 12 * mm, f"Quelle: {source.as_posix()} | PDF ist separate Ansicht, XML bleibt Modellquelle.")

    out.parent.mkdir(parents=True, exist_ok=True)
    c.showPage()
    c.save()
    print(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render EK-003 BPMN XML as a clean human-readable PDF.")
    parser.add_argument("source")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    render(Path(args.source), Path(args.out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
