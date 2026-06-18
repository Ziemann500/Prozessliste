#!/usr/bin/env python3
from __future__ import annotations

import argparse
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "dc": "http://www.omg.org/spec/DD/20100524/DC",
    "di": "http://www.omg.org/spec/DD/20100524/DI",
}

EVENT_TYPES = {"startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent"}
GATEWAY_TYPES = {"exclusiveGateway", "parallelGateway", "inclusiveGateway"}
TASK_TYPES = {
    "task",
    "userTask",
    "manualTask",
    "serviceTask",
    "businessRuleTask",
    "sendTask",
    "receiveTask",
}


def clean_md(text: str) -> str:
    text = text.replace("`", "")
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def first_md_bullet(text: str, prefixes: list[str]) -> str:
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("- "):
            continue
        value = clean_md(line[2:])
        for prefix in prefixes:
            if value.startswith(prefix):
                return value[len(prefix):].strip()
    return ""


def md_section(text: str, name: str) -> str:
    pattern = re.compile(r"^##\s+" + re.escape(name) + r"\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return ""
    next_match = re.search(r"^##\s+", text[match.end():], re.MULTILINE)
    end = match.end() + next_match.start() if next_match else len(text)
    return text[match.end():end].strip()


def md_table(section: str) -> tuple[list[str], list[list[str]]]:
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("|")]
    if len(lines) < 3:
        return [], []
    header = [clean_md(cell) for cell in lines[0].strip("|").split("|")]
    rows = []
    for line in lines[2:]:
        cells = [clean_md(cell) for cell in line.strip("|").split("|")]
        if len(cells) < len(header):
            cells += [""] * (len(header) - len(cells))
        rows.append(cells[:len(header)])
    return header, rows


def row_get(header: list[str], row: list[str], name: str) -> str:
    for idx, item in enumerate(header):
        if item.lower() == name.lower() and idx < len(row):
            return row[idx].strip()
    return ""


def extract_process_frame(process_md: Path | None) -> list[str]:
    if not process_md or not process_md.exists():
        return []
    text = process_md.read_text(encoding="utf-8", errors="ignore")
    kurz = md_section(text, "Kurzdefinition")
    abgrenzung = md_section(text, "BPMN-Abgrenzung")
    activities = md_section(text, "Aktivitaeten")
    trigger = first_md_bullet(kurz + "\n" + abgrenzung, ["Startpunkt / Start-Event:", "Prozessgrenze Start:"])
    output = first_md_bullet(kurz, ["Ergebnis / fachlicher Output:"])
    if not output:
        output = first_md_bullet(kurz + "\n" + abgrenzung, ["Endpunkt(e) / End-Event(s):", "Prozessgrenze Ende:"])

    inputs: list[str] = []
    header, rows = md_table(activities)
    for row in rows:
        value = row_get(header, row, "Input")
        if value and value not in inputs:
            inputs.append(value)
        if len(inputs) >= 2:
            break

    result = []
    if trigger:
        result.append(f"Trigger: {trigger}")
    if inputs:
        result.append(f"Input: {'; '.join(inputs)}")
    if output:
        result.append(f"Output: {output}")
    return result


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def wrap(text: str, max_width: float, font: str = "Helvetica", size: int = 8) -> list[str]:
    words = text.split()
    lines: list[str] = []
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


def draw_centered(c: canvas.Canvas, text: str, x: float, y: float, w: float, h: float, size: int = 8, bold: bool = False):
    font = "Helvetica-Bold" if bold else "Helvetica"
    lines = wrap(text, max(w - 8, 12), font, size)
    line_h = size + 2
    start_y = y + h / 2 + (len(lines) - 1) * line_h / 2 - size / 3
    c.setFont(font, size)
    c.setFillColor(colors.black)
    for idx, line in enumerate(lines):
        c.drawCentredString(x + w / 2, start_y - idx * line_h, line)


def parse_bpmn(source: Path):
    tree = ET.parse(source)
    root = tree.getroot()
    process = root.find("bpmn:process", NS)
    if process is None:
        raise SystemExit("Keine bpmn:process-Struktur gefunden.")

    names: dict[str, str] = {}
    types: dict[str, str] = {}
    flow_labels: dict[str, str] = {}
    lane_names: dict[str, str] = {}

    for el in process.iter():
        tag = local_name(el.tag)
        eid = el.attrib.get("id")
        if not eid:
            continue
        if tag == "lane":
            lane_names[eid] = el.attrib.get("name", eid)
        elif tag == "sequenceFlow":
            flow_labels[eid] = el.attrib.get("name", "")
        elif tag in EVENT_TYPES or tag in GATEWAY_TYPES or tag in TASK_TYPES:
            names[eid] = el.attrib.get("name", eid)
            types[eid] = tag

    shapes = {}
    labels = {}
    for shape in root.findall(".//bpmndi:BPMNShape", NS):
        bid = shape.attrib.get("bpmnElement")
        bounds = shape.find("dc:Bounds", NS)
        if not bid or bounds is None:
            continue
        shapes[bid] = tuple(float(bounds.attrib[key]) for key in ("x", "y", "width", "height"))
        label_bounds = shape.find("bpmndi:BPMNLabel/dc:Bounds", NS)
        if label_bounds is not None:
            labels[bid] = tuple(float(label_bounds.attrib[key]) for key in ("x", "y", "width", "height"))

    edges = {}
    for edge in root.findall(".//bpmndi:BPMNEdge", NS):
        bid = edge.attrib.get("bpmnElement")
        points = []
        for wp in edge.findall("di:waypoint", NS):
            points.append((float(wp.attrib["x"]), float(wp.attrib["y"])))
        if bid and len(points) >= 2:
            edges[bid] = points

    process_name = process.attrib.get("name", source.stem)
    return process_name, names, types, flow_labels, lane_names, shapes, labels, edges


def draw_edge_line(c: canvas.Canvas, points: list[tuple[float, float]], label: str | None = None):
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1.0)
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        c.line(x1, y1, x2, y2)
    if label:
        mid = points[len(points) // 2]
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.black)
        c.drawString(mid[0] + 4, mid[1] + 4, label)


def draw_arrow_head(c: canvas.Canvas, points: list[tuple[float, float]]):
    c.setFillColor(colors.black)
    x1, y1 = points[-2]
    x2, y2 = points[-1]
    angle = math.atan2(y2 - y1, x2 - x1)
    head = 7
    spread = 4
    back_x = x2 - head * math.cos(angle)
    back_y = y2 - head * math.sin(angle)
    left_x = back_x + spread * math.cos(angle + math.pi / 2)
    left_y = back_y + spread * math.sin(angle + math.pi / 2)
    right_x = back_x + spread * math.cos(angle - math.pi / 2)
    right_y = back_y + spread * math.sin(angle - math.pi / 2)
    path = c.beginPath()
    path.moveTo(x2, y2)
    path.lineTo(left_x, left_y)
    path.lineTo(right_x, right_y)
    path.close()
    c.drawPath(path, stroke=0, fill=1)


def render(source: Path, out: Path, process_md: Path | None = None):
    process_name, names, types, flow_labels, lane_names, shapes, labels, edges = parse_bpmn(source)
    if not shapes:
        raise SystemExit("Keine BPMN-DI-Shapes gefunden.")
    process_frame = extract_process_frame(process_md)

    min_x = min(x for x, _, _, _ in shapes.values())
    min_y = min(y for _, y, _, _ in shapes.values())
    max_x = max(x + w for x, _, w, _ in shapes.values())
    max_y = max(y + h for _, y, _, h in shapes.values())
    diagram_w = max_x - min_x
    diagram_h = max_y - min_y

    base_w, base_h = landscape(A3)
    margin = 34
    title_h = 70 if process_frame else 34
    if diagram_w / max(diagram_h, 1) > 2.6:
        page_w = max(base_w, diagram_w * 0.78 + 2 * margin)
        page_h = max(base_h, diagram_h * 0.78 + 2 * margin + title_h)
    else:
        page_w, page_h = base_w, base_h
    content_w = page_w - 2 * margin
    content_h = page_h - 2 * margin - title_h
    scale = min(content_w / diagram_w, content_h / diagram_h)
    drawn_w = diagram_w * scale
    drawn_h = diagram_h * scale
    x_offset = margin + (content_w - drawn_w) / 2
    y_offset = margin + (content_h - drawn_h) / 2

    def tx(x: float) -> float:
        return x_offset + (x - min_x) * scale

    def ty(y: float) -> float:
        return y_offset + (max_y - y) * scale

    def rect_coords(bounds):
        x, y, w, h = bounds
        return tx(x), ty(y + h), w * scale, h * scale

    c = canvas.Canvas(str(out), pagesize=(page_w, page_h))
    c.setTitle(process_name)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(margin, page_h - 22, process_name)
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_h - 34, "BPMN-Zeichnung aus Layout-XML")
    if process_frame:
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.HexColor("#1f2933"))
        y = page_h - 47
        for item in process_frame[:3]:
            text = item
            if len(text) > 180:
                text = text[:177].rstrip() + "..."
            c.drawString(margin, y, text)
            y -= 10
        c.setFillColor(colors.black)

    # Lanes first.
    for bid, bounds in shapes.items():
        if bid not in lane_names:
            continue
        x, y, w, h = rect_coords(bounds)
        c.setFillColor(colors.HexColor("#f7f9fc"))
        c.setStrokeColor(colors.HexColor("#8a94a6"))
        c.rect(x, y, w, h, stroke=1, fill=1)
        c.saveState()
        c.translate(x + 10, y + h / 2)
        c.rotate(90)
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(colors.HexColor("#1f2933"))
        c.drawCentredString(0, 0, lane_names[bid])
        c.restoreState()

    # Edge lines first, so node fills hide any line interior at symbol borders.
    for fid, points in edges.items():
        transformed = [(tx(x), ty(y)) for x, y in points]
        draw_edge_line(c, transformed, flow_labels.get(fid))

    # Flow nodes.
    for bid, bounds in shapes.items():
        if bid in lane_names:
            continue
        x, y, w, h = rect_coords(bounds)
        typ = types.get(bid, "")
        name = names.get(bid, bid)
        if typ in EVENT_TYPES:
            r = min(w, h) / 2
            c.setFillColor(colors.white)
            c.setStrokeColor(colors.black)
            c.setLineWidth(2 if typ == "endEvent" else 1)
            c.circle(x + w / 2, y + h / 2, r, stroke=1, fill=1)
            c.setLineWidth(1)
            if bid in labels:
                lx, ly, lw, lh = rect_coords(labels[bid])
                draw_centered(c, name, lx, ly, lw, lh, size=6)
            else:
                draw_centered(c, name, x - 20, y - 28, w + 40, 24, size=6)
        elif typ in GATEWAY_TYPES:
            path = c.beginPath()
            path.moveTo(x + w / 2, y + h)
            path.lineTo(x + w, y + h / 2)
            path.lineTo(x + w / 2, y)
            path.lineTo(x, y + h / 2)
            path.close()
            c.setFillColor(colors.white)
            c.setStrokeColor(colors.black)
            c.drawPath(path, stroke=1, fill=1)
            symbol = "X" if typ == "exclusiveGateway" else "+"
            draw_centered(c, symbol, x, y, w, h, size=12, bold=True)
            if bid in labels:
                lx, ly, lw, lh = rect_coords(labels[bid])
                draw_centered(c, name, lx, ly, lw, lh, size=6)
            else:
                draw_centered(c, name, x - 18, y - 22, w + 36, 18, size=6)
        else:
            fill = "#eef7ee" if typ == "serviceTask" else "#fff8e8" if typ == "businessRuleTask" else "#ffffff"
            c.setFillColor(colors.HexColor(fill))
            c.setStrokeColor(colors.black)
            c.roundRect(x, y, w, h, 5, stroke=1, fill=1)
            label = re.sub(r"Task$", "", typ) if typ else ""
            if label:
                c.setFont("Helvetica", 5)
                c.setFillColor(colors.HexColor("#59636e"))
                c.drawString(x + 4, y + h - 8, label)
            draw_centered(c, name, x, y, w, h, size=7)

    # Arrow heads last. Their tips sit on the visible symbol border, so there
    # is no rendered gap between arrow and event/gateway/task outline.
    for _fid, points in edges.items():
        transformed = [(tx(x), ty(y)) for x, y in points]
        draw_arrow_head(c, transformed)

    c.setFont("Helvetica", 7)
    c.setFillColor(colors.HexColor("#4b5563"))
    c.drawString(margin, 18, "Technischer Hinweis: PDF wurde aus BPMN-XML/BPMN-DI erzeugt.")
    out.parent.mkdir(parents=True, exist_ok=True)
    c.showPage()
    c.save()


def main() -> int:
    parser = argparse.ArgumentParser(description="Render simple BPMN XML with DI coordinates to PDF.")
    parser.add_argument("source")
    parser.add_argument("--out", required=True)
    parser.add_argument("--process-md", type=Path)
    args = parser.parse_args()
    render(Path(args.source), Path(args.out), args.process_md)
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
