#!/usr/bin/env python3
"""
Static visual/layout checker for BPMN XML files with BPMN-DI coordinates.

The checker is intentionally heuristic. It helps Codex find objective layout
issues before or alongside a visual review of the rendered SVG/PNG.

Usage:
    python bpmn_visual_static_check.py process.bpmn \
        --output reports/process.visual.json \
        --markdown reports/process.visual.md \
        --min-score 9.5
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

Point = Tuple[float, float]


def local_name(tag: str) -> str:
    if "}" in tag:
        return tag.rsplit("}", 1)[1]
    return tag


@dataclass
class Shape:
    di_id: str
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
    di_id: str
    element_id: str
    kind: str
    name: str
    source_ref: str
    target_ref: str
    waypoints: List[Point]


@dataclass
class Issue:
    severity: str  # error | warning | info
    code: str
    message: str
    elements: List[str]
    penalty: float


LANE_LIKE = {"lane", "participant", "pool"}
EVENT_LIKE = {"startEvent", "endEvent", "intermediateThrowEvent", "intermediateCatchEvent", "boundaryEvent"}
GATEWAY_LIKE = {"exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway", "complexGateway"}
TASK_LIKE = {
    "task",
    "userTask",
    "serviceTask",
    "manualTask",
    "scriptTask",
    "businessRuleTask",
    "sendTask",
    "receiveTask",
    "subProcess",
    "callActivity",
}


def parse_bpmn(path: Path) -> Tuple[Dict[str, Dict[str, str]], List[Shape], List[Edge]]:
    tree = ET.parse(path)
    root = tree.getroot()

    elements: Dict[str, Dict[str, str]] = {}
    sequence_flows: Dict[str, Dict[str, str]] = {}

    for el in root.iter():
        lid = el.attrib.get("id")
        if not lid:
            continue
        kind = local_name(el.tag)
        name = el.attrib.get("name", "")
        data = {"kind": kind, "name": name}
        if "sourceRef" in el.attrib:
            data["sourceRef"] = el.attrib.get("sourceRef", "")
        if "targetRef" in el.attrib:
            data["targetRef"] = el.attrib.get("targetRef", "")
        elements[lid] = data
        if kind == "sequenceFlow":
            sequence_flows[lid] = data

    shapes: List[Shape] = []
    edges: List[Edge] = []

    for el in root.iter():
        kind = local_name(el.tag)
        if kind == "BPMNShape":
            di_id = el.attrib.get("id", "")
            element_id = el.attrib.get("bpmnElement", "")
            bounds = None
            for child in el:
                if local_name(child.tag) == "Bounds":
                    bounds = child
                    break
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
            element = elements.get(element_id, {})
            shapes.append(
                Shape(
                    di_id=di_id,
                    element_id=element_id,
                    kind=element.get("kind", "unknown"),
                    name=element.get("name", ""),
                    x=x,
                    y=y,
                    width=w,
                    height=h,
                    label_x=label_x,
                    label_y=label_y,
                    label_width=label_w,
                    label_height=label_h,
                )
            )
        elif kind == "BPMNEdge":
            di_id = el.attrib.get("id", "")
            element_id = el.attrib.get("bpmnElement", "")
            points: List[Point] = []
            for child in el:
                if local_name(child.tag) == "waypoint":
                    try:
                        points.append((float(child.attrib["x"]), float(child.attrib["y"])))
                    except (KeyError, ValueError):
                        pass
            flow = sequence_flows.get(element_id, {})
            edges.append(
                Edge(
                    di_id=di_id,
                    element_id=element_id,
                    kind=elements.get(element_id, {}).get("kind", "unknown"),
                    name=elements.get(element_id, {}).get("name", ""),
                    source_ref=flow.get("sourceRef", ""),
                    target_ref=flow.get("targetRef", ""),
                    waypoints=points,
                )
            )

    return elements, shapes, edges


def is_main_shape(shape: Shape) -> bool:
    return shape.kind not in LANE_LIKE and shape.width > 0 and shape.height > 0


def shape_contains_center(container: Shape, shape: Shape) -> bool:
    cx, cy = shape.center
    return container.x <= cx <= container.right and container.y <= cy <= container.bottom


def rect_overlap(a: Shape, b: Shape) -> float:
    x_overlap = max(0.0, min(a.right, b.right) - max(a.x, b.x))
    y_overlap = max(0.0, min(a.bottom, b.bottom) - max(a.y, b.y))
    return x_overlap * y_overlap


def rect_gap(a: Shape, b: Shape) -> float:
    dx = max(a.x - b.right, b.x - a.right, 0.0)
    dy = max(a.y - b.bottom, b.y - a.bottom, 0.0)
    return math.hypot(dx, dy)


def orientation(a: Point, b: Point, c: Point) -> int:
    val = (b[1] - a[1]) * (c[0] - b[0]) - (b[0] - a[0]) * (c[1] - b[1])
    if abs(val) < 1e-9:
        return 0
    return 1 if val > 0 else 2


def on_segment(a: Point, b: Point, c: Point) -> bool:
    return min(a[0], c[0]) - 1e-9 <= b[0] <= max(a[0], c[0]) + 1e-9 and min(a[1], c[1]) - 1e-9 <= b[1] <= max(a[1], c[1]) + 1e-9


def segments_intersect(p1: Point, q1: Point, p2: Point, q2: Point) -> bool:
    # Ignore shared endpoints or almost shared endpoints.
    endpoints = [p1, q1]
    other_endpoints = [p2, q2]
    for a in endpoints:
        for b in other_endpoints:
            if math.hypot(a[0] - b[0], a[1] - b[1]) < 2.0:
                return False

    o1 = orientation(p1, q1, p2)
    o2 = orientation(p1, q1, q2)
    o3 = orientation(p2, q2, p1)
    o4 = orientation(p2, q2, q1)

    if o1 != o2 and o3 != o4:
        return True
    if o1 == 0 and on_segment(p1, p2, q1):
        return True
    if o2 == 0 and on_segment(p1, q2, q1):
        return True
    if o3 == 0 and on_segment(p2, p1, q2):
        return True
    if o4 == 0 and on_segment(p2, q1, q2):
        return True
    return False


def segment_intersects_rect(p: Point, q: Point, shape: Shape, margin: float = 4.0) -> bool:
    # If both points are inside source/target rectangle this is likely a normal endpoint connection.
    x1, y1, x2, y2 = shape.x + margin, shape.y + margin, shape.right - margin, shape.bottom - margin
    if x2 <= x1 or y2 <= y1:
        return False
    corners = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
    sides = list(zip(corners, corners[1:] + corners[:1]))
    for a, b in sides:
        if segments_intersect(p, q, a, b):
            return True
    mid = ((p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0)
    return x1 < mid[0] < x2 and y1 < mid[1] < y2


def edge_segments(edge: Edge) -> Iterable[Tuple[Point, Point]]:
    for i in range(len(edge.waypoints) - 1):
        yield edge.waypoints[i], edge.waypoints[i + 1]


def estimated_text_lines_needed(text: str, width: float) -> int:
    if not text.strip():
        return 0
    # Conservative estimate: average 7 px per character at typical BPMN font size.
    chars_per_line = max(8, int(max(width, 1) / 7.0))
    words = text.replace("\n", " ").split()
    if not words:
        return 1
    lines = 1
    current = 0
    for word in words:
        wlen = len(word)
        if current == 0:
            current = wlen
        elif current + 1 + wlen <= chars_per_line:
            current += 1 + wlen
        else:
            lines += 1
            current = wlen
    return lines


def max_text_lines_available(shape: Shape) -> int:
    if shape.label_width and shape.label_height and math.isfinite(shape.label_height):
        return max(1, int(max(shape.label_height - 4, 1) / 14.0))
    if shape.kind in EVENT_LIKE or shape.kind in GATEWAY_LIKE:
        # Event/gateway labels often sit outside the shape; be conservative.
        return 2
    return max(1, int(max(shape.height - 16, 1) / 14.0))


def label_width_available(shape: Shape) -> float:
    if shape.label_width and math.isfinite(shape.label_width):
        return shape.label_width
    return shape.width - 16


def distance_to_rect_boundary(point: Point, shape: Shape) -> float:
    x, y = point
    if shape.x <= x <= shape.right and shape.y <= y <= shape.bottom:
        return min(abs(x - shape.x), abs(x - shape.right), abs(y - shape.y), abs(y - shape.bottom))
    dx = 0.0 if shape.x <= x <= shape.right else min(abs(x - shape.x), abs(x - shape.right))
    dy = 0.0 if shape.y <= y <= shape.bottom else min(abs(y - shape.y), abs(y - shape.bottom))
    return math.hypot(dx, dy)


def distance_to_event_circle_boundary(point: Point, shape: Shape) -> float:
    cx, cy = shape.center
    radius = min(shape.width, shape.height) / 2.0
    return abs(math.hypot(point[0] - cx, point[1] - cy) - radius)


def signed_distance_to_event_circle_boundary(point: Point, shape: Shape) -> float:
    cx, cy = shape.center
    radius = min(shape.width, shape.height) / 2.0
    return math.hypot(point[0] - cx, point[1] - cy) - radius


def signed_distance_to_gateway_diamond_boundary(point: Point, shape: Shape) -> float:
    cx, cy = shape.center
    half_w = shape.width / 2.0
    half_h = shape.height / 2.0
    if half_w <= 0 or half_h <= 0:
        return 0.0
    normalized = abs(point[0] - cx) / half_w + abs(point[1] - cy) / half_h
    return (normalized - 1.0) * min(half_w, half_h)


def distance_to_gateway_diamond_boundary(point: Point, shape: Shape) -> float:
    return abs(signed_distance_to_gateway_diamond_boundary(point, shape))


def outside_rect_distance(point: Point, shape: Shape) -> float:
    x, y = point
    dx = max(shape.x - x, x - shape.right, 0.0)
    dy = max(shape.y - y, y - shape.bottom, 0.0)
    return math.hypot(dx, dy)


def endpoint_boundary_distance(point: Point, shape: Shape) -> float:
    if shape.kind in EVENT_LIKE:
        return distance_to_event_circle_boundary(point, shape)
    if shape.kind in GATEWAY_LIKE:
        return distance_to_gateway_diamond_boundary(point, shape)
    return distance_to_rect_boundary(point, shape)


def check_layout(
    elements: Dict[str, Dict[str, str]],
    shapes: List[Shape],
    edges: List[Edge],
    gate_score: float = 9.5,
) -> Dict[str, object]:
    issues: List[Issue] = []
    main_shapes = [s for s in shapes if is_main_shape(s)]
    shape_by_element = {s.element_id: s for s in shapes}

    if not shapes:
        issues.append(Issue("error", "missing_di_shapes", "Keine BPMNShape-Layoutinformationen gefunden.", [], 4.0))
    if not edges:
        issues.append(Issue("warning", "missing_di_edges", "Keine BPMNEdge-Waypoints gefunden oder keine Sequenzflüsse mit DI vorhanden.", [], 1.5))

    for s in shapes:
        if not all(math.isfinite(v) for v in [s.x, s.y, s.width, s.height]) or s.width <= 0 or s.height <= 0:
            issues.append(Issue("error", "invalid_bounds", f"Ungültige Bounds für {s.element_id}.", [s.element_id], 1.0))
        if s.kind in TASK_LIKE and (s.width < 110 or s.height < 55):
            issues.append(Issue("warning", "small_task", f"Task {s.element_id} wirkt klein ({s.width:.0f}x{s.height:.0f}).", [s.element_id], 0.3))
        if s.kind in GATEWAY_LIKE and (s.width < 38 or s.height < 38):
            issues.append(Issue("warning", "small_gateway", f"Gateway {s.element_id} wirkt klein ({s.width:.0f}x{s.height:.0f}).", [s.element_id], 0.2))
        if s.kind in EVENT_LIKE and abs(s.width - s.height) > 4:
            issues.append(
                Issue(
                    "error",
                    "event_not_circular",
                    f"Ereignis {s.element_id} hat nicht-quadratische Bounds ({s.width:.0f}x{s.height:.0f}); Pfeile koennen den sichtbaren Kreis verfehlen.",
                    [s.element_id],
                    0.8,
                )
            )
        if s.kind in GATEWAY_LIKE and abs(s.width - s.height) > 4:
            issues.append(
                Issue(
                    "warning",
                    "gateway_not_square",
                    f"Gateway {s.element_id} hat nicht-quadratische Bounds ({s.width:.0f}x{s.height:.0f}); Pfeile koennen das Symbol unsauber treffen.",
                    [s.element_id],
                    0.4,
                )
            )

    # Overlap and spacing checks.
    for i, a in enumerate(main_shapes):
        for b in main_shapes[i + 1 :]:
            area = rect_overlap(a, b)
            if area > 25:
                issues.append(
                    Issue(
                        "error",
                        "shape_overlap",
                        f"Elemente {a.element_id} und {b.element_id} überlappen sich (Fläche ca. {area:.0f} px²).",
                        [a.element_id, b.element_id],
                        1.0,
                    )
                )
            else:
                gap = rect_gap(a, b)
                if 0 < gap < 25:
                    issues.append(
                        Issue(
                            "warning",
                            "tight_spacing",
                            f"Elemente {a.element_id} und {b.element_id} stehen sehr eng beieinander (Abstand ca. {gap:.0f} px).",
                            [a.element_id, b.element_id],
                            0.15,
                        )
                    )

    # Text fit checks.
    for s in main_shapes:
        if not s.name.strip():
            continue
        needed = estimated_text_lines_needed(s.name, label_width_available(s))
        available = max_text_lines_available(s)
        if needed > available:
            issues.append(
                Issue(
                    "warning" if needed <= available + 1 else "error",
                    "label_may_not_fit",
                    f"Beschriftung von {s.element_id} benötigt geschätzt {needed} Zeilen, verfügbar sind ca. {available}.",
                    [s.element_id],
                    0.45 if needed <= available + 1 else 0.8,
                )
            )
        if len(s.name) > 80:
            issues.append(
                Issue(
                    "warning",
                    "very_long_label",
                    f"Beschriftung von {s.element_id} ist sehr lang ({len(s.name)} Zeichen).",
                    [s.element_id],
                    0.25,
                )
            )

    # Edge waypoint checks.
    for e in edges:
        if len(e.waypoints) < 2:
            issues.append(Issue("error", "edge_missing_waypoints", f"Kante {e.element_id} hat weniger als zwei Waypoints.", [e.element_id], 0.6))
            continue
        source_shape = shape_by_element.get(e.source_ref)
        target_shape = shape_by_element.get(e.target_ref)
        if source_shape is not None:
            if source_shape.kind in EVENT_LIKE:
                outside = signed_distance_to_event_circle_boundary(e.waypoints[0], source_shape)
                if outside > 1:
                    issues.append(
                        Issue(
                            "error",
                            "edge_source_gap_to_event",
                            f"Kante {e.element_id} startet ca. {outside:.0f} px ausserhalb des sichtbaren Ereigniskreises von {e.source_ref}.",
                            [e.element_id, e.source_ref],
                            0.9,
                        )
                    )
            elif source_shape.kind in GATEWAY_LIKE:
                outside = signed_distance_to_gateway_diamond_boundary(e.waypoints[0], source_shape)
                if outside > 1:
                    issues.append(
                        Issue(
                            "error",
                            "edge_source_gap_to_symbol",
                            f"Kante {e.element_id} startet ca. {outside:.0f} px ausserhalb des sichtbaren Gateway-Rands von {e.source_ref}.",
                            [e.element_id, e.source_ref],
                            0.9,
                        )
                    )
            else:
                outside = outside_rect_distance(e.waypoints[0], source_shape)
                if outside > 1:
                    issues.append(
                        Issue(
                            "error",
                            "edge_source_gap_to_symbol",
                            f"Kante {e.element_id} startet ca. {outside:.0f} px ausserhalb des sichtbaren Symbolbereichs von {e.source_ref}.",
                            [e.element_id, e.source_ref],
                            0.9,
                        )
                    )
            gap = endpoint_boundary_distance(e.waypoints[0], source_shape)
            if gap > 10:
                issues.append(
                    Issue(
                        "error",
                        "edge_source_misses_symbol",
                        f"Kante {e.element_id} startet ca. {gap:.0f} px neben dem sichtbaren Symbolrand von {e.source_ref}.",
                        [e.element_id, e.source_ref],
                        0.7,
                    )
                )
        if target_shape is not None:
            if target_shape.kind in EVENT_LIKE:
                outside = signed_distance_to_event_circle_boundary(e.waypoints[-1], target_shape)
                if outside > 1:
                    issues.append(
                        Issue(
                            "error",
                            "edge_target_gap_to_event",
                            f"Kante {e.element_id} endet ca. {outside:.0f} px ausserhalb des sichtbaren Ereigniskreises von {e.target_ref}.",
                            [e.element_id, e.target_ref],
                            0.9,
                        )
                    )
            elif target_shape.kind in GATEWAY_LIKE:
                outside = signed_distance_to_gateway_diamond_boundary(e.waypoints[-1], target_shape)
                if outside > 1:
                    issues.append(
                        Issue(
                            "error",
                            "edge_target_gap_to_symbol",
                            f"Kante {e.element_id} endet ca. {outside:.0f} px ausserhalb des sichtbaren Gateway-Rands von {e.target_ref}.",
                            [e.element_id, e.target_ref],
                            0.9,
                        )
                    )
            else:
                outside = outside_rect_distance(e.waypoints[-1], target_shape)
                if outside > 1:
                    issues.append(
                        Issue(
                            "error",
                            "edge_target_gap_to_symbol",
                            f"Kante {e.element_id} endet ca. {outside:.0f} px ausserhalb des sichtbaren Symbolbereichs von {e.target_ref}.",
                            [e.element_id, e.target_ref],
                            0.9,
                        )
                    )
            gap = endpoint_boundary_distance(e.waypoints[-1], target_shape)
            if gap > 10:
                issues.append(
                    Issue(
                        "error",
                        "edge_target_misses_symbol",
                        f"Kante {e.element_id} endet ca. {gap:.0f} px neben dem sichtbaren Symbolrand von {e.target_ref}.",
                        [e.element_id, e.target_ref],
                        0.7,
                    )
                )
        for p, q in edge_segments(e):
            if q[0] < p[0] - 20:
                issues.append(
                    Issue(
                        "warning",
                        "backtracking_edge",
                        f"Kante {e.element_id} enthält einen deutlichen Rücksprung nach links.",
                        [e.element_id],
                        0.25,
                    )
                )
                break

    # Edge crossings.
    segment_items: List[Tuple[str, Point, Point, str, str]] = []
    for e in edges:
        for p, q in edge_segments(e):
            segment_items.append((e.element_id, p, q, e.source_ref, e.target_ref))

    for i, (edge_a, p1, q1, source_a, target_a) in enumerate(segment_items):
        for edge_b, p2, q2, source_b, target_b in segment_items[i + 1 :]:
            if edge_a == edge_b:
                continue
            if {source_a, target_a} & {source_b, target_b}:
                continue
            if segments_intersect(p1, q1, p2, q2):
                issues.append(
                    Issue(
                        "warning",
                        "edge_crossing",
                        f"Sequenzflüsse {edge_a} und {edge_b} kreuzen sich wahrscheinlich.",
                        [edge_a, edge_b],
                        0.18,
                    )
                )

    # Edge through unrelated shapes.
    for e in edges:
        for p, q in edge_segments(e):
            for s in main_shapes:
                if s.element_id in {e.source_ref, e.target_ref}:
                    continue
                if segment_intersects_rect(p, q, s):
                    issues.append(
                        Issue(
                            "warning",
                            "edge_through_shape",
                            f"Kante {e.element_id} läuft wahrscheinlich durch Element {s.element_id}.",
                            [e.element_id, s.element_id],
                            0.35,
                        )
                    )

    # Canvas and density.
    if main_shapes:
        min_x = min(s.x for s in main_shapes)
        min_y = min(s.y for s in main_shapes)
        max_x = max(s.right for s in main_shapes)
        max_y = max(s.bottom for s in main_shapes)
        width = max_x - min_x
        height = max_y - min_y
        canvas_area = max(width * height, 1.0)
        shape_area = sum(s.width * s.height for s in main_shapes)
        density = shape_area / canvas_area
        if density > 0.36 and len(main_shapes) > 8:
            issues.append(Issue("warning", "high_density", f"Diagramm wirkt dicht: Shape-Fläche ca. {density:.0%} der nutzbaren Fläche.", [], 0.6))
        if len(main_shapes) > 40:
            issues.append(Issue("warning", "many_elements", f"Diagramm enthält viele Hauptelemente ({len(main_shapes)}). Teilprozessbildung prüfen.", [], 0.8))
        if width > 2800 or height > 1800:
            issues.append(Issue("warning", "large_canvas", f"Diagramm ist sehr groß ({width:.0f}x{height:.0f} px).", [], 0.4))
        aspect_ratio = width / max(height, 1.0)
        if aspect_ratio > 5.0 or (aspect_ratio > 4.0 and height < 650):
            issues.append(
                Issue(
                    "warning",
                    "strip_like_canvas",
                    f"Diagramm wirkt als breite, niedrige Prozessleiste ({width:.0f}x{height:.0f} px, Verhältnis {aspect_ratio:.1f}:1). PDF-/Seitennutzung visuell prüfen.",
                    [],
                    1.2,
                )
            )
        elif aspect_ratio > 3.5:
            issues.append(
                Issue(
                    "warning",
                    "extreme_aspect_ratio",
                    f"Diagramm hat ein auffälliges Breite-Höhe-Verhältnis ({width:.0f}x{height:.0f} px, Verhältnis {aspect_ratio:.1f}:1).",
                    [],
                    0.5,
                )
            )
    else:
        width = height = density = 0.0

    lane_shapes = [s for s in shapes if s.kind in LANE_LIKE]
    for lane in lane_shapes:
        contained = [s for s in main_shapes if shape_contains_center(lane, s)]
        if not contained:
            issues.append(
                Issue(
                    "warning",
                    "empty_lane",
                    f"Lane/Pool '{lane.name or lane.element_id}' enthaelt keine sichtbaren BPMN-Hauptelemente. Leere oder irrefuehrende Lanes entfernen oder fachlich klaeren.",
                    [lane.element_id],
                    0.8,
                )
            )

    # Score.
    score = 10.0
    max_penalty_by_code = {
        "shape_overlap": 3.0,
        "label_may_not_fit": 2.0,
        "edge_crossing": 2.0,
        "edge_through_shape": 1.6,
        "edge_source_misses_symbol": 2.0,
        "edge_target_misses_symbol": 2.0,
        "edge_source_gap_to_event": 2.0,
        "edge_target_gap_to_event": 2.0,
        "edge_source_gap_to_symbol": 2.0,
        "edge_target_gap_to_symbol": 2.0,
        "event_not_circular": 2.0,
        "gateway_not_square": 1.2,
        "backtracking_edge": 1.2,
        "tight_spacing": 1.0,
        "strip_like_canvas": 1.2,
        "extreme_aspect_ratio": 0.8,
        "empty_lane": 1.2,
    }
    grouped: Dict[str, float] = {}
    for issue in issues:
        grouped[issue.code] = grouped.get(issue.code, 0.0) + issue.penalty
    for code, penalty in grouped.items():
        score -= min(penalty, max_penalty_by_code.get(code, 99.0))

    hard_caps: List[Tuple[float, str]] = []
    if not shapes:
        hard_caps.append((6.0, "missing_di_shapes"))
    if any(i.code == "shape_overlap" for i in issues):
        hard_caps.append((7.5, "shape_overlap"))
    if any(i.code == "label_may_not_fit" and i.severity == "error" for i in issues):
        hard_caps.append((7.9, "label_may_not_fit"))
    if any(i.code in {"edge_source_misses_symbol", "edge_target_misses_symbol", "edge_source_gap_to_event", "edge_target_gap_to_event", "edge_source_gap_to_symbol", "edge_target_gap_to_symbol", "event_not_circular"} for i in issues):
        hard_caps.append((7.9, "edge_endpoint_misses_symbol"))
    if len([i for i in issues if i.code == "edge_crossing"]) > max(4, len(main_shapes) // 4):
        hard_caps.append((7.9, "many_edge_crossings"))
    if len([i for i in issues if i.code == "backtracking_edge"]) > max(2, len(edges) // 4):
        hard_caps.append((7.9, "unclear_flow_direction"))
    if any(i.code == "strip_like_canvas" for i in issues):
        hard_caps.append((8.9, "strip_like_canvas"))
    elif any(i.code == "extreme_aspect_ratio" for i in issues):
        hard_caps.append((9.2, "extreme_aspect_ratio"))
    if any(i.code == "empty_lane" for i in issues):
        hard_caps.append((9.2, "empty_lane"))

    for cap, _reason in hard_caps:
        score = min(score, cap)
    score = max(0.0, min(10.0, score))

    passed_quality_gate = score >= gate_score and not any(cap < gate_score for cap, _ in hard_caps)

    return {
        "score": round(score, 2),
        "quality_gate_score": gate_score,
        "passed_quality_gate": passed_quality_gate,
        "passed_8_gate": passed_quality_gate,
        "hard_caps": [{"max_score": cap, "reason": reason} for cap, reason in hard_caps],
        "summary": {
            "element_count": len(elements),
            "shape_count": len(shapes),
            "main_shape_count": len(main_shapes),
            "edge_count": len(edges),
            "canvas_width": round(width, 1),
            "canvas_height": round(height, 1),
            "estimated_density": round(density, 3),
            "issue_count": len(issues),
            "error_count": len([i for i in issues if i.severity == "error"]),
            "warning_count": len([i for i in issues if i.severity == "warning"]),
        },
        "issues": [asdict(i) for i in issues],
    }


def write_markdown(report: Dict[str, object], path: Path, source: Path) -> None:
    summary = report["summary"]  # type: ignore[index]
    issues = report["issues"]  # type: ignore[index]
    gate_score = float(report.get("quality_gate_score", 9.5))
    passed_quality_gate = bool(report.get("passed_quality_gate", report.get("passed_8_gate", False)))
    status = "bestanden" if passed_quality_gate else "nicht bestanden"
    lines = [
        "# BPMN-Optikprüfung – statische DI-Prüfung",
        "",
        f"Datei: `{source}`",
        f"Status: **{status}**",
        f"Score: **{report['score']}/10**",
        f"Qualitäts-Gate {gate_score:g}/10: **{'erreicht' if passed_quality_gate else 'nicht erreicht'}**",
        "",
        "## Zusammenfassung",
        "",
        f"- BPMN-Elemente: {summary['element_count']}",
        f"- Shapes: {summary['shape_count']}",
        f"- Hauptelemente: {summary['main_shape_count']}",
        f"- Kanten: {summary['edge_count']}",
        f"- Canvas: {summary['canvas_width']} x {summary['canvas_height']} px",
        f"- Geschätzte Dichte: {summary['estimated_density']}",
        f"- Fehler: {summary['error_count']}",
        f"- Warnungen: {summary['warning_count']}",
        "",
    ]
    hard_caps = report.get("hard_caps", [])
    if hard_caps:
        lines += ["## Harte Caps", ""]
        for cap in hard_caps:  # type: ignore[assignment]
            lines.append(f"- Max. {cap['max_score']}/10 wegen `{cap['reason']}`")
        lines.append("")
    if issues:
        lines += ["## Befunde", ""]
        for issue in issues:  # type: ignore[assignment]
            elements = ", ".join(issue.get("elements", []))
            suffix = f" ({elements})" if elements else ""
            lines.append(f"- **{issue['severity']} / {issue['code']}**: {issue['message']}{suffix}")
    else:
        lines += ["## Befunde", "", "Keine statischen Layoutprobleme gefunden."]
    lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Static BPMN visual/layout checker based on BPMN-DI coordinates.")
    parser.add_argument("bpmn", type=Path, help="Path to BPMN XML file")
    parser.add_argument("--output", type=Path, help="Write JSON report to this path")
    parser.add_argument("--markdown", type=Path, help="Write Markdown report to this path")
    parser.add_argument("--min-score", type=float, default=9.5, help="Exit with code 2 if score is below this threshold or gate fails")
    args = parser.parse_args(argv)

    try:
        elements, shapes, edges = parse_bpmn(args.bpmn)
        report = check_layout(elements, shapes, edges, gate_score=args.min_score)
    except Exception as exc:  # noqa: BLE001 - CLI should return a useful report.
        report = {
            "score": 0.0,
            "quality_gate_score": args.min_score,
            "passed_quality_gate": False,
            "passed_8_gate": False,
            "hard_caps": [{"max_score": 0.0, "reason": "parse_error"}],
            "summary": {},
            "issues": [
                {
                    "severity": "error",
                    "code": "parse_error",
                    "message": f"BPMN konnte nicht gelesen werden: {exc}",
                    "elements": [],
                    "penalty": 10.0,
                }
            ],
        }

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.markdown:
        write_markdown(report, args.markdown, args.bpmn)

    if float(report["score"]) < args.min_score or not report.get("passed_quality_gate"):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
