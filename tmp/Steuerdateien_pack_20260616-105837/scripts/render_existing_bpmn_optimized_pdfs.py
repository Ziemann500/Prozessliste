#!/usr/bin/env python3
from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


NS = {"bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL"}


def q(tag: str) -> str:
    return "{" + NS["bpmn"] + "}" + tag


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_xml(path: Path):
    root = ET.parse(path).getroot()
    process = root.find(q("process"))
    if process is None:
        raise SystemExit(f"Keine bpmn:process-Struktur gefunden: {path}")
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


def wrap(text: str, width: float, font: str = "Helvetica", size: float = 8.5) -> list[str]:
    lines: list[str] = []
    current = ""
    for word in text.split():
        candidate = word if not current else current + " " + word
        if stringWidth(candidate, font, size) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def center_text(c: canvas.Canvas, text: str, x: float, y: float, w: float, h: float, size: float = 8.5, bold: bool = False):
    font = "Helvetica-Bold" if bold else "Helvetica"
    lines = wrap(text, w - 8, font, size)
    line_h = size + 2.5
    start_y = y + h / 2 + (len(lines) - 1) * line_h / 2 - size / 3
    c.setFont(font, size)
    c.setFillColor(colors.black)
    for idx, line in enumerate(lines):
        c.drawCentredString(x + w / 2, start_y - idx * line_h, line)


def draw_task(c: canvas.Canvas, x: float, y: float, w: float, h: float, text: str, typ: str):
    fill = {
        "serviceTask": "#eef7ee",
        "businessRuleTask": "#fff4d8",
        "sendTask": "#e8f4ff",
        "manualTask": "#fff0f0",
        "userTask": "#ffffff",
    }.get(typ, "#ffffff")
    c.setFillColor(colors.HexColor(fill))
    c.setStrokeColor(colors.black)
    c.setLineWidth(1)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)
    center_text(c, text, x, y, w, h, size=8.5)


def draw_event(c: canvas.Canvas, x: float, y: float, r: float, text: str, end: bool = False, label_pos: str = "below"):
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.black)
    c.setLineWidth(2 if end else 1)
    c.circle(x, y, r, stroke=1, fill=1)
    c.setLineWidth(1)
    if label_pos == "right":
        center_text(c, text, x + r + 4, y - 12, 38 * mm, 24, size=7.5)
    elif label_pos == "left":
        center_text(c, text, x - r - 38 * mm - 4, y - 12, 38 * mm, 24, size=7.5)
    else:
        center_text(c, text, x - 24 * mm, y - r - 24, 48 * mm, 22, size=7.5)


def draw_gateway(c: canvas.Canvas, x: float, y: float, s: float, text: str, label_dy: float = -27):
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
    center_text(c, text, x - 26 * mm, y + label_dy, 52 * mm, 20, size=7.5)


def arrow(c: canvas.Canvas, pts: list[tuple[float, float]], label: str = "", label_offset: tuple[float, float] = (4, 6)):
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
        mx = (pts[0][0] + pts[-1][0]) / 2 + label_offset[0]
        my = (pts[0][1] + pts[-1][1]) / 2 + label_offset[1]
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(colors.black)
        c.drawString(mx, my, label)


def draw_lanes(c: canvas.Canvas, margin: float, page_w: float, lanes: list[tuple[str, float, str]], header_w: float):
    for title, y, fill in lanes:
        lane_h = lanes[0][1] - y if False else None
    for idx, (title, y, fill) in enumerate(lanes):
        next_y = lanes[idx + 1][1] if idx + 1 < len(lanes) else 15 * mm
        h = y - next_y
        c.setFillColor(colors.HexColor(fill))
        c.setStrokeColor(colors.HexColor("#8a94a6"))
        c.rect(margin, next_y, page_w - 2 * margin, h, stroke=1, fill=1)
        c.setFillColor(colors.HexColor("#e9eef5"))
        c.rect(margin, next_y, header_w, h, stroke=1, fill=1)
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.HexColor("#4b5563"))
        c.drawString(margin + 3 * mm, next_y + h - 10, "Verantwortlich:")
        center_text(c, title, margin + 2 * mm, next_y + 8 * mm, header_w - 4 * mm, h - 18 * mm, size=8.5, bold=True)


def right(pos, node):
    x, y, w, h = pos[node]
    return x + w, y + h / 2


def left(pos, node):
    x, y, _w, h = pos[node]
    return x, y + h / 2


def event_r(pos, node, r):
    x, y = pos[node]
    return x + r, y


def event_l(pos, node, r):
    x, y = pos[node]
    return x - r, y


def render_ek002(source: Path, out: Path):
    _p, names, types, labels = parse_xml(source)
    page_w, page_h = 430 * mm, 150 * mm
    c = canvas.Canvas(str(out), pagesize=(page_w, page_h))
    margin = 12 * mm
    header_w = 40 * mm
    lane_top = page_h - 28 * mm
    lane_bottom = 25 * mm
    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 13 * mm, "EK-002 Bedarfe verteilen")
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 18 * mm, "Optimierte Lesedarstellung nach $bpmn-optik-pruefer | XML fachlich unveraendert")
    c.setFillColor(colors.HexColor("#f7f9fc"))
    c.setStrokeColor(colors.HexColor("#8a94a6"))
    c.rect(margin, lane_bottom, page_w - 2 * margin, lane_top - lane_bottom, stroke=1, fill=1)
    c.setFillColor(colors.HexColor("#e9eef5"))
    c.rect(margin, lane_bottom, header_w, lane_top - lane_bottom, stroke=1, fill=1)
    center_text(c, "Einkaufsleiter", margin + 2 * mm, lane_bottom, header_w - 4 * mm, lane_top - lane_bottom, size=8.5, bold=True)
    y = lane_bottom + 62 * mm
    x0 = margin + header_w + 14 * mm
    task_w, task_h = 38 * mm, 22 * mm
    step = 44 * mm
    r, gs = 6 * mm, 15 * mm
    pos = {
        "start": (x0, y),
        "t1": (x0 + step, y - task_h / 2, task_w, task_h),
        "t2": (x0 + 2 * step, y - task_h / 2, task_w, task_h),
        "gw1": (x0 + 3 * step + 8 * mm, y),
        "t3": (x0 + 4 * step, y - task_h / 2, task_w, task_h),
        "t4": (x0 + 5 * step, y - task_h / 2, task_w, task_h),
        "t5": (x0 + 6 * step, y - task_h / 2, task_w, task_h),
        "end_ok": (x0 + 7 * step + 8 * mm, y),
        "t6": (x0 + 4 * step, lane_bottom + 20 * mm, task_w, task_h),
        "end_absence": (x0 + 5 * step + 17 * mm, lane_bottom + 31 * mm),
    }
    draw_event(c, *pos["start"], r, names.get("start", "Start"), label_pos="below")
    for node in ["t1", "t2", "t3", "t4", "t5", "t6"]:
        draw_task(c, *pos[node], names.get(node, node), types.get(node, "task"))
    draw_gateway(c, *pos["gw1"], gs, names.get("gw1", "Gateway"), label_dy=-31)
    draw_event(c, *pos["end_ok"], r, names.get("end_ok", "Ende"), end=True, label_pos="below")
    draw_event(c, *pos["end_absence"], r, names.get("end_absence", "Ende"), end=True, label_pos="right")
    gwx, gwy = pos["gw1"]
    arrow(c, [event_r(pos, "start", r), left(pos, "t1")])
    arrow(c, [right(pos, "t1"), left(pos, "t2")])
    arrow(c, [right(pos, "t2"), (gwx - gs / 2, gwy)])
    arrow(c, [(gwx + gs / 2, gwy), left(pos, "t3")], labels.get("f6", "nein"), (5, 9))
    arrow(c, [right(pos, "t3"), left(pos, "t4")])
    arrow(c, [right(pos, "t4"), left(pos, "t5")])
    arrow(c, [right(pos, "t5"), event_l(pos, "end_ok", r)])
    arrow(c, [(gwx, gwy - gs / 2), (gwx, lane_bottom + 31 * mm), left(pos, "t6")], labels.get("f4", "ja"), (5, -2))
    arrow(c, [right(pos, "t6"), event_l(pos, "end_absence", r)])
    note_x, note_y = x0, lane_bottom + 4 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.roundRect(note_x, note_y, 168 * mm, 12 * mm, 3, stroke=1, fill=1)
    center_text(c, "ERP-kritisch: manuelles Markieren und Kopieren in separate Bestellvorschlaege; Copy-Paste-Kontrolle offen.", note_x, note_y, 168 * mm, 12 * mm, size=7.5)
    c.showPage()
    out.parent.mkdir(parents=True, exist_ok=True)
    c.save()
    print(out)


def render_ek001(source: Path, out: Path):
    _p, names, types, labels = parse_xml(source)
    page_w, page_h = 430 * mm, 138 * mm
    c = canvas.Canvas(str(out), pagesize=(page_w, page_h))
    margin, header_w = 12 * mm, 40 * mm
    lane_top, lane_bottom = page_h - 28 * mm, 24 * mm
    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 13 * mm, "EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen")
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 18 * mm, "Optimierte Lesedarstellung nach $bpmn-optik-pruefer | XML fachlich unveraendert")
    c.setFillColor(colors.HexColor("#f7f9fc"))
    c.rect(margin, lane_bottom, page_w - 2 * margin, lane_top - lane_bottom, stroke=1, fill=1)
    c.setFillColor(colors.HexColor("#e9eef5"))
    c.rect(margin, lane_bottom, header_w, lane_top - lane_bottom, stroke=1, fill=1)
    center_text(c, "Einkauf / Materialwirtschaft", margin + 2 * mm, lane_bottom, header_w - 4 * mm, lane_top - lane_bottom, size=8.5, bold=True)
    y = lane_bottom + 58 * mm
    x0 = margin + header_w + 14 * mm
    task_w, task_h, step = 39 * mm, 22 * mm, 45 * mm
    r, gs = 6 * mm, 15 * mm
    pos = {
        "start": (x0, y),
        "t1": (x0 + step, y - task_h / 2, task_w, task_h),
        "t2": (x0 + 2 * step, y - task_h / 2, task_w, task_h),
        "t3": (x0 + 3 * step, y - task_h / 2, task_w, task_h),
        "gw1": (x0 + 4 * step + 8 * mm, y),
        "t4": (x0 + 5 * step, y - task_h / 2, task_w, task_h),
        "t5": (x0 + 6 * step, y - task_h / 2, task_w, task_h),
        "end_ok": (x0 + 7 * step + 8 * mm, y),
        "end_skip": (x0 + 4 * step + 8 * mm, lane_bottom + 19 * mm),
    }
    draw_event(c, *pos["start"], r, names.get("start", "Start"), label_pos="below")
    for node in ["t1", "t2", "t3", "t4", "t5"]:
        draw_task(c, *pos[node], names.get(node, node), types.get(node, "task"))
    draw_gateway(c, *pos["gw1"], gs, names.get("gw1", "Gateway"), label_dy=-31)
    draw_event(c, *pos["end_ok"], r, names.get("end_ok", "Ende"), end=True, label_pos="below")
    draw_event(c, *pos["end_skip"], r, names.get("end_skip", "Ende"), end=True, label_pos="right")
    gwx, gwy = pos["gw1"]
    arrow(c, [event_r(pos, "start", r), left(pos, "t1")])
    arrow(c, [right(pos, "t1"), left(pos, "t2")])
    arrow(c, [right(pos, "t2"), left(pos, "t3")])
    arrow(c, [right(pos, "t3"), (gwx - gs / 2, gwy)])
    arrow(c, [(gwx + gs / 2, gwy), left(pos, "t4")], labels.get("f6", "nein"), (5, 9))
    arrow(c, [right(pos, "t4"), left(pos, "t5")])
    arrow(c, [right(pos, "t5"), event_l(pos, "end_ok", r)])
    arrow(c, [(gwx, gwy - gs / 2), (gwx, lane_bottom + 25 * mm), (pos["end_skip"][0], lane_bottom + 25 * mm), (pos["end_skip"][0], pos["end_skip"][1] + r)], labels.get("f5", "ja"), (5, -2))
    note_x, note_y = x0, lane_bottom + 4 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.roundRect(note_x, note_y, 160 * mm, 12 * mm, 3, stroke=1, fill=1)
    center_text(c, "Offen: Fehlerfall, wenn Bedarf in anderem Bestellvorschlag liegt oder dort geloescht wurde.", note_x, note_y, 160 * mm, 12 * mm, size=7.5)
    c.showPage()
    out.parent.mkdir(parents=True, exist_ok=True)
    c.save()
    print(out)


def render_mw001(source: Path, out: Path):
    _p, names, types, labels = parse_xml(source)
    page_w, page_h = 450 * mm, 210 * mm
    c = canvas.Canvas(str(out), pagesize=(page_w, page_h))
    margin, header_w = 12 * mm, 42 * mm
    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 13 * mm, "MW-001 Planungslauf durchfuehren")
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 18 * mm, "Optimierte Lesedarstellung nach $bpmn-optik-pruefer | XML fachlich unveraendert")
    lane_tops = [page_h - 28 * mm, page_h - 86 * mm, page_h - 144 * mm]
    lanes = [
        ("Materialwirtschaft", lane_tops[0], "#f7f9fc"),
        ("Einkaufsleiter / Leiter Projektierung", lane_tops[1], "#ffffff"),
        ("ERP-Verantwortlicher", lane_tops[2], "#fbfcf7"),
    ]
    draw_lanes(c, margin, page_w, lanes, header_w)
    y_sys, y_ctrl, y_erp = page_h - 58 * mm, page_h - 116 * mm, page_h - 174 * mm
    x0 = margin + header_w + 13 * mm
    task_w, task_h, step = 37 * mm, 22 * mm, 43 * mm
    r, gs = 6 * mm, 15 * mm
    pos = {
        "start": (x0, y_sys),
        "t1": (x0 + step, y_sys - task_h / 2, task_w, task_h),
        "t2": (x0 + 2 * step, y_sys - task_h / 2, task_w, task_h),
        "t3": (x0 + 3 * step, y_sys - task_h / 2, task_w, task_h),
        "gw1": (x0 + 4 * step + 8 * mm, y_sys),
        "t4": (x0 + 5 * step, y_sys - task_h / 2, task_w, task_h),
        "t5": (x0 + 6 * step, y_sys - task_h / 2, task_w, task_h),
        "end_ok": (x0 + 7 * step + 8 * mm, y_sys),
        "t6": (x0 + 4 * step, y_ctrl - task_h / 2, task_w, task_h),
        "t7": (x0 + 5 * step, y_ctrl - task_h / 2, task_w, task_h),
        "t8": (x0 + 5 * step, y_erp - task_h / 2, task_w, task_h),
        "end_error": (x0 + 6 * step + 18 * mm, y_erp),
    }
    draw_event(c, *pos["start"], r, names.get("start", "Start"), label_pos="below")
    for node in ["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8"]:
        draw_task(c, *pos[node], names.get(node, node), types.get(node, "task"))
    draw_gateway(c, *pos["gw1"], gs, names.get("gw1", "Gateway"), label_dy=-31)
    draw_event(c, *pos["end_ok"], r, names.get("end_ok", "Ende"), end=True, label_pos="right")
    draw_event(c, *pos["end_error"], r, names.get("end_error", "Ende"), end=True, label_pos="right")
    gwx, gwy = pos["gw1"]
    arrow(c, [event_r(pos, "start", r), left(pos, "t1")])
    arrow(c, [right(pos, "t1"), left(pos, "t2")])
    arrow(c, [right(pos, "t2"), left(pos, "t3")])
    arrow(c, [right(pos, "t3"), (gwx - gs / 2, gwy)])
    arrow(c, [(gwx + gs / 2, gwy), left(pos, "t4")], labels.get("f5", "ja"), (5, 9))
    arrow(c, [right(pos, "t4"), left(pos, "t5")])
    arrow(c, [right(pos, "t5"), event_l(pos, "end_ok", r)])
    arrow(c, [(gwx, gwy - gs / 2), (gwx, y_ctrl + 12 * mm), left(pos, "t6")], labels.get("f8", "nein"), (5, -2))
    arrow(c, [right(pos, "t6"), left(pos, "t7")])
    arrow(c, [right(pos, "t7"), (right(pos, "t7")[0] + 11 * mm, right(pos, "t7")[1]), (right(pos, "t7")[0] + 11 * mm, left(pos, "t8")[1]), left(pos, "t8")])
    arrow(c, [right(pos, "t8"), event_l(pos, "end_error", r)])
    note_x, note_y = x0 + 12 * mm, y_sys - 34 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.roundRect(note_x, note_y, 122 * mm, 12 * mm, 3, stroke=1, fill=1)
    center_text(c, "Inputs: Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, Bestellungen, Lagerbestand, Wiederbeschaffungszeiten, Preisdatenbank", note_x, note_y, 122 * mm, 12 * mm, size=7.2)
    c.showPage()
    out.parent.mkdir(parents=True, exist_ok=True)
    c.save()
    print(out)


def render_ek003(source: Path, out: Path):
    _p, names, types, labels = parse_xml(source)
    page_w, page_h = 545 * mm, 165 * mm
    c = canvas.Canvas(str(out), pagesize=(page_w, page_h))
    margin, header_w = 12 * mm, 40 * mm
    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 13 * mm, "EK-003 Einkaufsmenge festlegen")
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 18 * mm, "Optimierte Lesedarstellung nach $bpmn-optik-pruefer | XML fachlich unveraendert")
    lane_top = page_h - 28 * mm
    lane_mid = 86 * mm
    lane_bottom = 22 * mm
    for title, y0, y1, fill in [
        ("Einkaeufer", lane_mid, lane_top, "#f7f9fc"),
        ("Einkaufsleiter", lane_bottom, lane_mid, "#fbfcf7"),
    ]:
        c.setFillColor(colors.HexColor(fill))
        c.rect(margin, y0, page_w - 2 * margin, y1 - y0, stroke=1, fill=1)
        c.setFillColor(colors.HexColor("#e9eef5"))
        c.rect(margin, y0, header_w, y1 - y0, stroke=1, fill=1)
        center_text(c, title, margin + 2 * mm, y0, header_w - 4 * mm, y1 - y0, size=8.5, bold=True)
    y = lane_mid + 32 * mm
    x0 = margin + header_w + 14 * mm
    task_w, task_h, step = 36 * mm, 21 * mm, 41 * mm
    r, gs = 6 * mm, 15 * mm
    pos = {
        "start": (x0, y),
        "t1": (x0 + step, y - task_h / 2, task_w, task_h),
        "t2": (x0 + 2 * step, y - task_h / 2, task_w, task_h),
        "t3": (x0 + 3 * step, y - task_h / 2, task_w, task_h),
        "gw1": (x0 + 4 * step + 8 * mm, y),
        "t5": (x0 + 5 * step, y + 20 * mm, task_w, task_h),
        "t4": (x0 + 6 * step, y - task_h / 2, task_w, task_h),
        "gw2": (x0 + 7 * step + 8 * mm, y),
        "t6": (x0 + 8 * step, y + 20 * mm, task_w, task_h),
        "gw3": (x0 + 9 * step + 8 * mm, y),
        "end_ok": (x0 + 10 * step + 13 * mm, y),
        "t7": (x0 + 9 * step, lane_bottom + 22 * mm, task_w, task_h),
    }
    draw_event(c, *pos["start"], r, names.get("start", "Start"), label_pos="below")
    for node in ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]:
        draw_task(c, *pos[node], names.get(node, node), types.get(node, "task"))
    for node in ["gw1", "gw2", "gw3"]:
        draw_gateway(c, *pos[node], gs, names.get(node, "Gateway"), label_dy=-31)
    draw_event(c, *pos["end_ok"], r, names.get("end_ok", "Ende"), end=True, label_pos="right")
    arrow(c, [event_r(pos, "start", r), left(pos, "t1")])
    arrow(c, [right(pos, "t1"), left(pos, "t2")])
    arrow(c, [right(pos, "t2"), left(pos, "t3")])
    arrow(c, [right(pos, "t3"), (pos["gw1"][0] - gs / 2, pos["gw1"][1])])
    arrow(c, [(pos["gw1"][0] + gs / 2, pos["gw1"][1]), left(pos, "t4")], labels.get("f7", "nein"), (5, 9))
    arrow(c, [(pos["gw1"][0], pos["gw1"][1] + gs / 2), (pos["gw1"][0], pos["t5"][1] + task_h / 2), left(pos, "t5")], labels.get("f5", "ja"), (5, 6))
    arrow(c, [right(pos, "t5"), (left(pos, "t4")[0], right(pos, "t5")[1]), left(pos, "t4")])
    arrow(c, [right(pos, "t4"), (pos["gw2"][0] - gs / 2, pos["gw2"][1])])
    arrow(c, [(pos["gw2"][0] + gs / 2, pos["gw2"][1]), (pos["gw3"][0] - gs / 2, pos["gw3"][1])], labels.get("f11", "nein"), (5, 9))
    arrow(c, [(pos["gw2"][0], pos["gw2"][1] + gs / 2), (pos["gw2"][0], pos["t6"][1] + task_h / 2), left(pos, "t6")], labels.get("f9", "ja"), (5, 6))
    arrow(c, [right(pos, "t6"), (pos["gw3"][0] - gs / 2, right(pos, "t6")[1]), (pos["gw3"][0] - gs / 2, pos["gw3"][1])])
    arrow(c, [(pos["gw3"][0] + gs / 2, pos["gw3"][1]), event_l(pos, "end_ok", r)], labels.get("f14", "nein"), (5, 9))
    arrow(c, [(pos["gw3"][0], pos["gw3"][1] - gs / 2), (pos["gw3"][0], left(pos, "t7")[1]), left(pos, "t7")], labels.get("f12", "ja"), (5, -2))
    arrow(c, [right(pos, "t7"), (pos["end_ok"][0] - r, right(pos, "t7")[1]), event_l(pos, "end_ok", r)])
    note_x, note_y = x0, lane_bottom + 5 * mm
    c.setFillColor(colors.HexColor("#f3f4f6"))
    c.roundRect(note_x, note_y, 190 * mm, 12 * mm, 3, stroke=1, fill=1)
    center_text(c, "Offen: Terminaufteilungsregel, fehlende Preiszeile, fehlende/falsche VPE oder MOQ und Kriterien fuer Rueckfrage an Einkaufsleiter.", note_x, note_y, 190 * mm, 12 * mm, size=7.5)
    c.showPage()
    out.parent.mkdir(parents=True, exist_ok=True)
    c.save()
    print(out)


def main() -> int:
    jobs = [
        (render_mw001, Path("prozessinventur/bpmn/xml/einkauf/MW-001-planungslauf-durchfuehren.bpmn"), Path("prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-lesbar.pdf")),
        (render_ek001, Path("prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn"), Path("prozessinventur/bpmn/zeichnungen/einkauf/EK-001-bestellvorschlag-generieren-lesbar.pdf")),
        (render_ek002, Path("prozessinventur/bpmn/xml/einkauf/EK-002-bedarfe-verteilen.bpmn"), Path("prozessinventur/bpmn/zeichnungen/einkauf/EK-002-bedarfe-verteilen-lesbar.pdf")),
        (render_ek003, Path("prozessinventur/bpmn/xml/einkauf/EK-003-einkaufsmenge-festlegen.bpmn"), Path("prozessinventur/bpmn/zeichnungen/einkauf/EK-003-einkaufsmenge-festlegen-lesbar.pdf")),
    ]
    for render, source, out in jobs:
        render(source, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
