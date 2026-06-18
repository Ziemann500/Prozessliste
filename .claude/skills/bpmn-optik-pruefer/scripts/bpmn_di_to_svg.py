#!/usr/bin/env python3
"""
Create a simple dependency-free SVG preview from BPMN XML with BPMN-DI.

This is not a replacement for the target BPMN renderer. It gives Codex and
reviewers a visual fallback when no renderer exists in the project.
"""

from __future__ import annotations

import argparse
import html
import math
import sys
import textwrap
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

Point = Tuple[float, float]


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[1] if "}" in tag else tag


@dataclass
class Shape:
    element_id: str
    kind: str
    name: str
    x: float
    y: float
    width: float
    height: float
    label_x: Optional[float] = None
    label_y: Optional[float] = None
    label_width: Optional[float] = None
    label_height: Optional[float] = None

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def bottom(self) -> float:
        return self.y + self.height

    @property
    def center(self) -> Point:
        return (self.x + self.width / 2.0, self.y + self.height / 2.0)


@dataclass
class Edge:
    element_id: str
    name: str
    source_ref: str
    target_ref: str
    waypoints: List[Point]


LANE_LIKE = {"lane", "participant", "pool"}
EVENT_LIKE = {"startEvent", "endEvent", "intermediateThrowEvent", "intermediateCatchEvent", "boundaryEvent"}
GATEWAY_LIKE = {"exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway", "complexGateway"}


def parse_bpmn(path: Path) -> Tuple[Dict[str, Dict[str, str]], List[Shape], List[Edge]]:
    root = ET.parse(path).getroot()
    elements: Dict[str, Dict[str, str]] = {}
    sequence_flows: Dict[str, Dict[str, str]] = {}

    for el in root.iter():
        eid = el.attrib.get("id")
        if not eid:
            continue
        kind = local_name(el.tag)
        data = {"kind": kind, "name": el.attrib.get("name", "")}
        if "sourceRef" in el.attrib:
            data["sourceRef"] = el.attrib.get("sourceRef", "")
        if "targetRef" in el.attrib:
            data["targetRef"] = el.attrib.get("targetRef", "")
        elements[eid] = data
        if kind == "sequenceFlow":
            sequence_flows[eid] = data

    shapes: List[Shape] = []
    edges: List[Edge] = []

    for el in root.iter():
        kind = local_name(el.tag)
        if kind == "BPMNShape":
            element_id = el.attrib.get("bpmnElement", "")
            bounds = next((child for child in el if local_name(child.tag) == "Bounds"), None)
            if bounds is None:
                continue
            label_bounds = None
            for child in el:
                if local_name(child.tag) == "BPMNLabel":
                    for label_child in child:
                        if local_name(label_child.tag) == "Bounds":
                            label_bounds = label_child
                            break
            try:
                x = float(bounds.attrib.get("x", "nan"))
                y = float(bounds.attrib.get("y", "nan"))
                w = float(bounds.attrib.get("width", "nan"))
                h = float(bounds.attrib.get("height", "nan"))
                if label_bounds is not None:
                    label_x = float(label_bounds.attrib.get("x", "nan"))
                    label_y = float(label_bounds.attrib.get("y", "nan"))
                    label_w = float(label_bounds.attrib.get("width", "nan"))
                    label_h = float(label_bounds.attrib.get("height", "nan"))
                else:
                    label_x = label_y = label_w = label_h = None
            except ValueError:
                continue
            if not all(math.isfinite(v) for v in [x, y, w, h]):
                continue
            data = elements.get(element_id, {})
            shapes.append(Shape(element_id, data.get("kind", "unknown"), data.get("name", ""), x, y, w, h, label_x, label_y, label_w, label_h))
        elif kind == "BPMNEdge":
            element_id = el.attrib.get("bpmnElement", "")
            waypoints: List[Point] = []
            for child in el:
                if local_name(child.tag) == "waypoint":
                    try:
                        waypoints.append((float(child.attrib["x"]), float(child.attrib["y"])))
                    except (KeyError, ValueError):
                        pass
            data = elements.get(element_id, {})
            flow = sequence_flows.get(element_id, {})
            edges.append(
                Edge(
                    element_id=element_id,
                    name=data.get("name", ""),
                    source_ref=flow.get("sourceRef", ""),
                    target_ref=flow.get("targetRef", ""),
                    waypoints=waypoints,
                )
            )
    return elements, shapes, edges


def wrap_label(text: str, width: float) -> List[str]:
    text = " ".join(text.split())
    if not text:
        return []
    chars = max(8, int(width / 7.0))
    return textwrap.wrap(text, width=chars, break_long_words=False, break_on_hyphens=True)[:5]


def text_svg(text: str, x: float, y: float, width: float, font_size: int = 12, max_lines: int = 5) -> str:
    lines = wrap_label(text, width)[:max_lines]
    if not lines:
        return ""
    line_height = font_size + 2
    start_y = y - (len(lines) - 1) * line_height / 2.0
    parts = [f'<text x="{x:.1f}" y="{start_y:.1f}" text-anchor="middle" dominant-baseline="middle" font-family="Arial, sans-serif" font-size="{font_size}">']
    for idx, line in enumerate(lines):
        dy = 0 if idx == 0 else line_height
        parts.append(f'<tspan x="{x:.1f}" dy="{dy}">{html.escape(line)}</tspan>')
    parts.append("</text>")
    return "".join(parts)


def render_shape(shape: Shape, offset_x: float, offset_y: float) -> str:
    x, y = shape.x + offset_x, shape.y + offset_y
    w, h = shape.width, shape.height
    cx, cy = x + w / 2.0, y + h / 2.0
    label = shape.name or shape.element_id
    stroke = "#222"
    fill = "#fff"

    if shape.kind in LANE_LIKE:
        return (
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#fafafa" stroke="#777" stroke-width="1"/>'
            f'<text x="{x + 8:.1f}" y="{y + 18:.1f}" font-family="Arial, sans-serif" font-size="12" font-weight="bold">{html.escape(label)}</text>'
        )
    if shape.kind in EVENT_LIKE:
        r = min(w, h) / 2.0
        extra = ""
        if shape.kind == "endEvent":
            extra = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{max(r - 3, 1):.1f}" fill="none" stroke="{stroke}" stroke-width="2"/>'
        if shape.name and shape.label_x is not None and shape.label_y is not None and shape.label_width and shape.label_height:
            label_svg = text_svg(shape.name, shape.label_x + offset_x + shape.label_width / 2.0, shape.label_y + offset_y + shape.label_height / 2.0, shape.label_width, font_size=11, max_lines=4)
        else:
            label_svg = text_svg(shape.name, cx, y + h + 16, max(100, w * 3), font_size=11, max_lines=2) if shape.name else ""
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>{extra}{label_svg}'
    if shape.kind in GATEWAY_LIKE:
        points = f"{cx:.1f},{y:.1f} {x + w:.1f},{cy:.1f} {cx:.1f},{y + h:.1f} {x:.1f},{cy:.1f}"
        label_svg = text_svg("?", cx, cy, w, font_size=16, max_lines=1)
        if shape.name and shape.label_x is not None and shape.label_y is not None and shape.label_width and shape.label_height:
            name_svg = text_svg(shape.name, shape.label_x + offset_x + shape.label_width / 2.0, shape.label_y + offset_y + shape.label_height / 2.0, shape.label_width, font_size=11, max_lines=4)
        else:
            name_svg = text_svg(shape.name, cx, y + h + 16, max(120, w * 3), font_size=11, max_lines=2) if shape.name else ""
        return f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>{label_svg}{name_svg}'
    # Default task/subprocess style
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" ry="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        f'{text_svg(label, cx, cy, max(w - 16, 30), font_size=12, max_lines=5)}'
    )


def render_edge(edge: Edge, offset_x: float, offset_y: float) -> str:
    if len(edge.waypoints) < 2:
        return ""
    points = " ".join(f"{x + offset_x:.1f},{y + offset_y:.1f}" for x, y in edge.waypoints)
    label_svg = ""
    if edge.name:
        mid = edge.waypoints[len(edge.waypoints) // 2]
        label_svg = text_svg(edge.name, mid[0] + offset_x, mid[1] + offset_y - 8, 120, font_size=11, max_lines=2)
    return f'<polyline points="{points}" fill="none" stroke="#222" stroke-width="1.5" marker-end="url(#arrow)"/>{label_svg}'


def build_svg(shapes: List[Shape], edges: List[Edge], title: str) -> str:
    if not shapes:
        return "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"800\" height=\"200\"><text x=\"20\" y=\"40\">Keine BPMN-DI-Shapes gefunden.</text></svg>"
    min_x = min(s.x for s in shapes)
    min_y = min(s.y for s in shapes)
    max_x = max(s.right for s in shapes)
    max_y = max(s.bottom for s in shapes)
    for e in edges:
        for x, y in e.waypoints:
            min_x = min(min_x, x)
            min_y = min(min_y, y)
            max_x = max(max_x, x)
            max_y = max(max_y, y)
    for s in shapes:
        if s.label_x is not None and s.label_y is not None and s.label_width and s.label_height:
            min_x = min(min_x, s.label_x)
            min_y = min(min_y, s.label_y)
            max_x = max(max_x, s.label_x + s.label_width)
            max_y = max(max_y, s.label_y + s.label_height)
    margin = 40
    offset_x = margin - min_x
    offset_y = margin - min_y
    width = max_x - min_x + margin * 2
    height = max_y - min_y + margin * 2

    lane_shapes = [s for s in shapes if s.kind in LANE_LIKE]
    main_shapes = [s for s in shapes if s.kind not in LANE_LIKE]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height:.0f}" viewBox="0 0 {width:.0f} {height:.0f}">',
        "<defs>",
        '<marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0,0 L0,6 L9,3 z" fill="#222"/></marker>',
        "</defs>",
        f'<title>{html.escape(title)}</title>',
        '<rect x="0" y="0" width="100%" height="100%" fill="white"/>',
    ]
    for s in sorted(lane_shapes, key=lambda sh: (sh.y, sh.x)):
        parts.append(render_shape(s, offset_x, offset_y))
    for e in edges:
        parts.append(render_edge(e, offset_x, offset_y))
    for s in sorted(main_shapes, key=lambda sh: (sh.y, sh.x)):
        parts.append(render_shape(s, offset_x, offset_y))
    parts.append("</svg>")
    return "\n".join(parts)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Create a simple SVG preview from BPMN-DI coordinates.")
    parser.add_argument("bpmn", type=Path, help="Path to BPMN XML file")
    parser.add_argument("--output", type=Path, required=True, help="Output SVG file")
    args = parser.parse_args(argv)

    try:
        _elements, shapes, edges = parse_bpmn(args.bpmn)
        svg = build_svg(shapes, edges, args.bpmn.name)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(svg, encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
