#!/usr/bin/env python3
"""Create simple BPMN 2.0 XML from BPMN-MD tables in a process definition.

The script is intentionally dependency-free. It validates the project's
BPMN-MD contract and writes importable BPMN 2.0 XML. By default the XML is
model-only and layout-independent. Basic BPMN DI can be added explicitly.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from collections import defaultdict, deque
from pathlib import Path
import xml.etree.ElementTree as ET

BPMN = "http://www.omg.org/spec/BPMN/20100524/MODEL"
BPMNDI = "http://www.omg.org/spec/BPMN/20100524/DI"
DC = "http://www.omg.org/spec/DD/20100524/DC"
DI = "http://www.omg.org/spec/DD/20100524/DI"
XSI = "http://www.w3.org/2001/XMLSchema-instance"

ET.register_namespace("", BPMN)
ET.register_namespace("bpmndi", BPMNDI)
ET.register_namespace("dc", DC)
ET.register_namespace("di", DI)
ET.register_namespace("xsi", XSI)

SUPPORTED_TYPES = {
    "startEvent",
    "endEvent",
    "task",
    "userTask",
    "manualTask",
    "serviceTask",
    "businessRuleTask",
    "sendTask",
    "receiveTask",
    "exclusiveGateway",
    "parallelGateway",
    "inclusiveGateway",
    "intermediateCatchEvent",
    "intermediateThrowEvent",
}

TYPE_ALIASES = {
    "start": "startEvent",
    "start_event": "startEvent",
    "start-event": "startEvent",
    "ende": "endEvent",
    "end": "endEvent",
    "end_event": "endEvent",
    "end-event": "endEvent",
    "aktivitaet": "task",
    "activity": "task",
    "aufgabe": "task",
    "benutzeraufgabe": "userTask",
    "user_task": "userTask",
    "user-task": "userTask",
    "manuell": "manualTask",
    "manual_task": "manualTask",
    "service_task": "serviceTask",
    "business_rule_task": "businessRuleTask",
    "send_task": "sendTask",
    "receive_task": "receiveTask",
    "xor": "exclusiveGateway",
    "exclusive": "exclusiveGateway",
    "exclusive_gateway": "exclusiveGateway",
    "exklusivgateway": "exclusiveGateway",
    "parallel": "parallelGateway",
    "parallel_gateway": "parallelGateway",
    "inclusive": "inclusiveGateway",
    "inclusive_gateway": "inclusiveGateway",
}

ID_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*$")


def q(ns: str, tag: str) -> str:
    return "{" + ns + "}" + tag


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip().strip('"').strip("'")
        meta[key.strip()] = value
    return meta


def find_heading(lines: list[str], accepted: set[str]) -> int | None:
    for i, line in enumerate(lines):
        m = re.match(r"^#{2,6}\s+(.+?)\s*$", line)
        if m and m.group(1).strip().lower() in accepted:
            return i
    return None


def parse_markdown_table_after(lines: list[str], heading_index: int) -> list[dict[str, str]]:
    table_lines: list[str] = []
    started = False
    for line in lines[heading_index + 1 :]:
        if re.match(r"^#{1,6}\s+", line) and started:
            break
        if line.strip().startswith("|") and line.strip().endswith("|"):
            table_lines.append(line.strip())
            started = True
        elif started and line.strip() == "":
            continue
        elif started:
            break
    if len(table_lines) < 2:
        return []
    headers = [cell.strip().lower() for cell in table_lines[0].strip("|").split("|")]
    rows: list[dict[str, str]] = []
    for line in table_lines[1:]:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if all(re.fullmatch(r"-+", c.replace(" ", "")) for c in cells):
            continue
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        row = {headers[i]: cells[i] for i in range(len(headers))}
        if any(value.strip() for value in row.values()):
            rows.append(row)
    return rows


def normalize_type(raw: str) -> str:
    value = raw.strip()
    if not value:
        return value
    if value in SUPPORTED_TYPES:
        return value
    key = value.lower().replace(" ", "_")
    return TYPE_ALIASES.get(key, value)


def get_first(row: dict[str, str], keys: list[str]) -> str:
    for key in keys:
        if key in row:
            return row[key].strip()
    return ""


def extract_bpmn_xml_block(text: str) -> str | None:
    m = re.search(r"```\s*bpmn-xml\s*\n(.*?)\n```", text, flags=re.IGNORECASE | re.DOTALL)
    if not m:
        return None
    xml = m.group(1).strip()
    if xml and not xml.startswith("<!--"):
        return xml
    return None


def parse_bpmn_md(text: str) -> tuple[dict[str, str], list[dict[str, str]], list[dict[str, str]]]:
    meta = parse_frontmatter(text)
    lines = text.splitlines()
    element_heading = find_heading(lines, {"bpmn-elemente", "elemente"})
    flow_heading = find_heading(lines, {"bpmn-flows", "flows", "sequence-flows", "sequence flows"})
    if element_heading is None:
        raise ValueError("Missing heading '### BPMN-Elemente'.")
    if flow_heading is None:
        raise ValueError("Missing heading '### BPMN-Flows'.")
    raw_elements = parse_markdown_table_after(lines, element_heading)
    raw_flows = parse_markdown_table_after(lines, flow_heading)
    elements: list[dict[str, str]] = []
    flows: list[dict[str, str]] = []
    for row in raw_elements:
        eid = get_first(row, ["id", "element_id", "element-id"])
        etype = normalize_type(get_first(row, ["typ", "type", "elementtyp", "element type"]))
        name = get_first(row, ["name", "bezeichnung"])
        lane = get_first(row, ["lane", "rolle", "role"])
        rule_refs = get_first(row, ["regel_refs", "regel-refs", "regeln", "rule_refs"])
        description = get_first(row, ["beschreibung", "description"])
        if eid or etype or name:
            elements.append({
                "id": eid,
                "type": etype,
                "name": name,
                "lane": lane or "Hauptprozess",
                "rule_refs": rule_refs,
                "description": description,
            })
    for row in raw_flows:
        fid = get_first(row, ["id", "flow_id", "flow-id"])
        source = get_first(row, ["von", "from", "source", "sourceRef", "source_ref"])
        target = get_first(row, ["nach", "to", "target", "targetRef", "target_ref"])
        label = get_first(row, ["label", "name", "bezeichnung"])
        condition = get_first(row, ["bedingung", "condition", "conditionExpression"])
        if fid or source or target:
            flows.append({"id": fid, "source": source, "target": target, "label": label, "condition": condition})
    return meta, elements, flows


def validate(meta: dict[str, str], elements: list[dict[str, str]], flows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    if not elements:
        errors.append("No BPMN elements found.")
    if not flows:
        errors.append("No BPMN flows found.")

    ids: set[str] = set()
    for e in elements:
        eid = e["id"]
        if not eid or eid.lower() in {"offen", "tbd", "todo"}:
            errors.append("Element has missing or placeholder id.")
            continue
        if not ID_RE.match(eid):
            errors.append(f"Element id '{eid}' is not a valid BPMN XML id.")
        if eid in ids:
            errors.append(f"Duplicate element id '{eid}'.")
        ids.add(eid)
        if e["type"] not in SUPPORTED_TYPES:
            errors.append(f"Element '{eid}' has unsupported type '{e['type']}'.")
        if not e["name"] or e["name"].lower() in {"offen", "tbd", "todo"}:
            errors.append(f"Element '{eid}' has missing or placeholder name.")
        if e["type"] not in {"startEvent", "endEvent"} and (not e["lane"] or e["lane"].lower() in {"offen", "tbd", "todo"}):
            errors.append(f"Element '{eid}' needs a concrete lane/role.")

    flow_ids: set[str] = set()
    incoming: dict[str, list[str]] = defaultdict(list)
    outgoing: dict[str, list[str]] = defaultdict(list)
    for f in flows:
        fid = f["id"]
        if not fid or fid.lower() in {"offen", "tbd", "todo"}:
            errors.append("Flow has missing or placeholder id.")
            continue
        if not ID_RE.match(fid):
            errors.append(f"Flow id '{fid}' is not a valid BPMN XML id.")
        if fid in flow_ids:
            errors.append(f"Duplicate flow id '{fid}'.")
        flow_ids.add(fid)
        if f["source"] not in ids:
            errors.append(f"Flow '{fid}' references unknown source '{f['source']}'.")
        if f["target"] not in ids:
            errors.append(f"Flow '{fid}' references unknown target '{f['target']}'.")
        if f["source"] == f["target"] and f["source"]:
            errors.append(f"Flow '{fid}' is a self-loop.")
        if f["source"] in ids and f["target"] in ids:
            outgoing[f["source"]].append(fid)
            incoming[f["target"]].append(fid)

    start_events = [e for e in elements if e["type"] == "startEvent"]
    end_events = [e for e in elements if e["type"] == "endEvent"]
    if not start_events:
        errors.append("Process needs at least one startEvent.")
    if not end_events:
        errors.append("Process needs at least one endEvent.")

    for e in elements:
        eid = e["id"]
        etype = e["type"]
        if eid not in ids:
            continue
        if etype == "startEvent" and incoming.get(eid):
            errors.append(f"Start event '{eid}' must not have incoming flows.")
        if etype == "startEvent" and not outgoing.get(eid):
            errors.append(f"Start event '{eid}' needs an outgoing flow.")
        if etype == "endEvent" and outgoing.get(eid):
            errors.append(f"End event '{eid}' must not have outgoing flows.")
        if etype == "endEvent" and not incoming.get(eid):
            errors.append(f"End event '{eid}' needs an incoming flow.")
        if etype not in {"startEvent", "endEvent"}:
            if not incoming.get(eid):
                errors.append(f"Element '{eid}' needs at least one incoming flow.")
            if not outgoing.get(eid):
                errors.append(f"Element '{eid}' needs at least one outgoing flow.")
        if etype in {"exclusiveGateway", "inclusiveGateway", "parallelGateway"}:
            if len(incoming.get(eid, [])) < 2 and len(outgoing.get(eid, [])) < 2:
                errors.append(f"Gateway '{eid}' must split or join at least two flows.")
            if etype in {"exclusiveGateway", "inclusiveGateway"} and len(outgoing.get(eid, [])) >= 2:
                for f in flows:
                    if f["source"] == eid and not (f["label"] or f["condition"]):
                        errors.append(f"Outgoing flow '{f['id']}' from gateway '{eid}' needs label or condition.")

    if start_events and not errors:
        graph = defaultdict(list)
        for f in flows:
            graph[f["source"]].append(f["target"])
        seen: set[str] = set()
        queue = deque(e["id"] for e in start_events)
        while queue:
            node = queue.popleft()
            if node in seen:
                continue
            seen.add(node)
            queue.extend(graph.get(node, []))
        for e in elements:
            if e["id"] not in seen:
                errors.append(f"Element '{e['id']}' is not reachable from any startEvent.")

    return errors


def element_dimensions(etype: str) -> tuple[int, int]:
    if etype in {"startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent"}:
        return 36, 36
    if etype in {"exclusiveGateway", "parallelGateway", "inclusiveGateway"}:
        return 50, 50
    return 130, 80


def process_id_from_meta(meta: dict[str, str], source: Path) -> str:
    raw = meta.get("id") or source.stem
    raw = raw.replace("-", "_")
    raw = re.sub(r"[^A-Za-z0-9_]+", "_", raw)
    if not raw or raw[0].isdigit():
        raw = "Process_" + raw
    return "Process_" + raw if not raw.startswith("Process_") else raw


def create_xml(
    meta: dict[str, str],
    elements: list[dict[str, str]],
    flows: list[dict[str, str]],
    source: Path,
    include_di: bool = False,
) -> ET.ElementTree:
    process_id = process_id_from_meta(meta, source)
    process_name = meta.get("prozessname") or meta.get("name") or source.stem
    definitions = ET.Element(q(BPMN, "definitions"), {
        "id": "Definitions_" + process_id,
        "targetNamespace": "https://prozessinventur.local/bpmn",
    })
    process = ET.SubElement(definitions, q(BPMN, "process"), {
        "id": process_id,
        "name": process_name,
        "isExecutable": "false",
    })

    lanes_order: list[str] = []
    lane_to_elements: dict[str, list[str]] = defaultdict(list)
    for e in elements:
        lane = e.get("lane") or "Hauptprozess"
        if lane not in lanes_order:
            lanes_order.append(lane)
        lane_to_elements[lane].append(e["id"])

    if lanes_order:
        lane_set = ET.SubElement(process, q(BPMN, "laneSet"), {"id": "LaneSet_" + process_id})
        for idx, lane in enumerate(lanes_order, start=1):
            lane_id = "Lane_" + re.sub(r"[^A-Za-z0-9_]+", "_", lane.strip())
            if not ID_RE.match(lane_id):
                lane_id = f"Lane_{idx}"
            lane_el = ET.SubElement(lane_set, q(BPMN, "lane"), {"id": lane_id, "name": lane})
            for eid in lane_to_elements[lane]:
                ref = ET.SubElement(lane_el, q(BPMN, "flowNodeRef"))
                ref.text = eid

    incoming: dict[str, list[str]] = defaultdict(list)
    outgoing: dict[str, list[str]] = defaultdict(list)
    for f in flows:
        outgoing[f["source"]].append(f["id"])
        incoming[f["target"]].append(f["id"])

    for e in elements:
        node = ET.SubElement(process, q(BPMN, e["type"]), {"id": e["id"], "name": e["name"]})
        for fid in incoming.get(e["id"], []):
            inc = ET.SubElement(node, q(BPMN, "incoming"))
            inc.text = fid
        for fid in outgoing.get(e["id"], []):
            out = ET.SubElement(node, q(BPMN, "outgoing"))
            out.text = fid
        if e.get("rule_refs"):
            doc = ET.SubElement(node, q(BPMN, "documentation"))
            doc.text = "Regel-Refs: " + e["rule_refs"]

    for f in flows:
        attrs = {"id": f["id"], "sourceRef": f["source"], "targetRef": f["target"]}
        if f.get("label"):
            attrs["name"] = f["label"]
        sf = ET.SubElement(process, q(BPMN, "sequenceFlow"), attrs)
        if f.get("condition"):
            cond = ET.SubElement(sf, q(BPMN, "conditionExpression"), {q(XSI, "type"): "tFormalExpression"})
            cond.text = f["condition"]

    if include_di:
        diagram = ET.SubElement(definitions, q(BPMNDI, "BPMNDiagram"), {"id": "BPMNDiagram_" + process_id})
        plane = ET.SubElement(diagram, q(BPMNDI, "BPMNPlane"), {"id": "BPMNPlane_" + process_id, "bpmnElement": process_id})

        lane_y = {lane: 80 + idx * 160 for idx, lane in enumerate(lanes_order or ["Hauptprozess"])}
        lane_height = 140
        max_x = 180 + max(1, len(elements)) * 180
        for idx, lane in enumerate(lanes_order, start=1):
            lane_id = "Lane_" + re.sub(r"[^A-Za-z0-9_]+", "_", lane.strip())
            if not ID_RE.match(lane_id):
                lane_id = f"Lane_{idx}"
            shape = ET.SubElement(plane, q(BPMNDI, "BPMNShape"), {"id": "Shape_" + lane_id, "bpmnElement": lane_id, "isHorizontal": "true"})
            ET.SubElement(shape, q(DC, "Bounds"), {"x": "60", "y": str(lane_y[lane] - 40), "width": str(max_x), "height": str(lane_height)})

        positions: dict[str, tuple[int, int, int, int]] = {}
        lane_counts: dict[str, int] = defaultdict(int)
        for e in elements:
            lane = e.get("lane") or "Hauptprozess"
            lane_counts[lane] += 1
            x = 140 + (lane_counts[lane] - 1) * 180
            y = lane_y.get(lane, 80) + 20
            w, h = element_dimensions(e["type"])
            positions[e["id"]] = (x, y, w, h)
            shape = ET.SubElement(plane, q(BPMNDI, "BPMNShape"), {"id": "Shape_" + e["id"], "bpmnElement": e["id"]})
            ET.SubElement(shape, q(DC, "Bounds"), {"x": str(x), "y": str(y), "width": str(w), "height": str(h)})

        for f in flows:
            edge = ET.SubElement(plane, q(BPMNDI, "BPMNEdge"), {"id": "Edge_" + f["id"], "bpmnElement": f["id"]})
            sx, sy, sw, sh = positions[f["source"]]
            tx, ty, tw, th = positions[f["target"]]
            ET.SubElement(edge, q(DI, "waypoint"), {"x": str(sx + sw), "y": str(sy + sh // 2)})
            ET.SubElement(edge, q(DI, "waypoint"), {"x": str(tx), "y": str(ty + th // 2)})

    try:
        ET.indent(definitions, space="  ")
    except AttributeError:
        pass
    return ET.ElementTree(definitions)


def validate_existing_xml(xml_text: str) -> list[str]:
    try:
        root = ET.fromstring(xml_text.encode("utf-8"))
    except ET.ParseError as exc:
        return [f"bpmn-xml block is not well-formed XML: {exc}"]
    tag = root.tag.split("}", 1)[-1]
    if tag != "definitions":
        return ["bpmn-xml block root element must be bpmn:definitions."]
    return []


def process_file(path: Path, out: Path | None, validate_only: bool, include_di: bool = False) -> int:
    text = read_text(path)
    xml_block = extract_bpmn_xml_block(text)
    if xml_block:
        errors = validate_existing_xml(xml_block)
        if errors:
            for error in errors:
                print("ERROR:", error, file=sys.stderr)
            return 1
        if validate_only:
            print(f"OK: {path} contains well-formed bpmn-xml block.")
            return 0
        if out is None:
            out = path.with_suffix(".bpmn")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(xml_block + "\n", encoding="utf-8")
        print(f"Wrote {out}")
        return 0

    try:
        meta, elements, flows = parse_bpmn_md(text)
    except ValueError as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 1
    errors = validate(meta, elements, flows)
    if errors:
        for error in errors:
            print("ERROR:", error, file=sys.stderr)
        return 1
    if validate_only:
        print(f"OK: {path} BPMN-MD validates.")
        return 0
    if out is None:
        out = path.with_suffix(".bpmn")
    out.parent.mkdir(parents=True, exist_ok=True)
    tree = create_xml(meta, elements, flows, path, include_di=include_di)
    tree.write(out, encoding="utf-8", xml_declaration=True)
    print(f"Wrote {out}")
    return 0


def self_test() -> int:
    sample = '''---
id: EK-TEST
abteilung: Einkauf
prozessname: "Testprozess"
bpmn_status: md_notation_bereit
---
# Testprozess

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Bedarf liegt vor | Einkauf |  |  |
| t1 | userTask | Bedarf pruefen | Einkauf |  |  |
| gw1 | exclusiveGateway | Bedarf plausibel? | Einkauf | REG-EK-TEST-001 |  |
| t2 | userTask | Klaerung anstossen | Einkauf |  |  |
| end_ok | endEvent | Bedarf ist freigegeben | Einkauf |  |  |
| end_no | endEvent | Bedarf ist zur Klaerung | Einkauf |  |  |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | gw1 |  |  |
| f3 | gw1 | end_ok | ja | Bedarf ist plausibel |
| f4 | gw1 | t2 | nein | Bedarf ist unklar |
| f5 | t2 | end_no |  |  |
'''
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "test.md"
        out = Path(tmp) / "test.bpmn"
        src.write_text(sample, encoding="utf-8")
        rc = process_file(src, out, validate_only=False)
        if rc != 0 or not out.exists():
            return 1
        errors = validate_existing_xml(out.read_text(encoding="utf-8"))
        if errors:
            for error in errors:
                print("ERROR:", error, file=sys.stderr)
            return 1
    print("OK: self-test passed.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate BPMN-MD and create BPMN 2.0 XML.")
    parser.add_argument("source", nargs="?", help="Markdown process definition file")
    parser.add_argument("--out", help="Output BPMN XML file")
    parser.add_argument("--validate-only", action="store_true", help="Only validate, do not write XML")
    parser.add_argument("--with-di", action="store_true", help="Also write basic BPMN diagram layout coordinates")
    parser.add_argument("--self-test", action="store_true", help="Run an internal self-test")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if not args.source:
        parser.error("source is required unless --self-test is used")
    source = Path(args.source)
    if not source.exists():
        print(f"ERROR: source not found: {source}", file=sys.stderr)
        return 1
    out = Path(args.out) if args.out else None
    return process_file(source, out, args.validate_only, include_di=args.with_di)


if __name__ == "__main__":
    raise SystemExit(main())
