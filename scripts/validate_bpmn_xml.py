#!/usr/bin/env python3
"""Validate generated BPMN XML against the project's BPMN baseline rules.

This is not a full official BPMN 2.0 XSD validation. It checks the generated
model for well-formed XML, BPMN namespace structure, lanes, flow nodes and
sequence-flow references. Official schema/tool validation remains required
before final BPMN approval.
"""
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from pathlib import Path


BPMN = "http://www.omg.org/spec/BPMN/20100524/MODEL"
ALLOWED_NODES = {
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


def q(tag: str) -> str:
    return "{" + BPMN + "}" + tag


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        return [f"XML ist nicht wohlgeformt: {exc}"]

    if root.tag != q("definitions"):
        errors.append("Root-Element muss bpmn:definitions sein.")

    processes = root.findall(q("process"))
    if len(processes) != 1:
        errors.append(f"Erwartet genau einen bpmn:process, gefunden: {len(processes)}.")
        return errors
    process = processes[0]

    nodes: dict[str, str] = {}
    flows: dict[str, tuple[str, str, str]] = {}
    incoming: dict[str, list[str]] = defaultdict(list)
    outgoing: dict[str, list[str]] = defaultdict(list)

    for child in process:
        tag = local(child.tag)
        cid = child.attrib.get("id", "")
        if tag in ALLOWED_NODES:
            if not cid:
                errors.append(f"{tag} ohne id.")
                continue
            if cid in nodes:
                errors.append(f"Doppelte Node-ID: {cid}.")
            nodes[cid] = tag
        elif tag == "sequenceFlow":
            fid = cid
            source = child.attrib.get("sourceRef", "")
            target = child.attrib.get("targetRef", "")
            label = child.attrib.get("name", "")
            if not fid:
                errors.append("sequenceFlow ohne id.")
                continue
            if fid in flows:
                errors.append(f"Doppelte Flow-ID: {fid}.")
            flows[fid] = (source, target, label)

    if not nodes:
        errors.append("Keine BPMN-Knoten gefunden.")
    if not flows:
        errors.append("Keine sequenceFlows gefunden.")

    lane_set = process.find(q("laneSet"))
    if lane_set is None:
        errors.append("laneSet fehlt; Verantwortlichkeiten sind nicht sichtbar.")
    else:
        lane_refs: set[str] = set()
        for lane in lane_set.findall(q("lane")):
            name = lane.attrib.get("name", "").strip()
            if not name or name.lower() in {"offen", "tbd", "system"}:
                errors.append(f"Lane '{lane.attrib.get('id', '')}' hat keine klare verantwortliche Rolle.")
            refs = [ref.text for ref in lane.findall(q("flowNodeRef")) if ref.text]
            if not refs:
                errors.append(f"Lane '{name or lane.attrib.get('id', '')}' enthaelt keine flowNodeRefs.")
            for ref in refs:
                if ref not in nodes:
                    errors.append(f"Lane '{name}' referenziert unbekannten Knoten '{ref}'.")
                lane_refs.add(ref)
        for node_id in nodes:
            if node_id not in lane_refs:
                errors.append(f"Knoten '{node_id}' ist keiner Lane zugeordnet.")

    for fid, (source, target, label) in flows.items():
        if source not in nodes:
            errors.append(f"Flow '{fid}' referenziert unbekannte Quelle '{source}'.")
        if target not in nodes:
            errors.append(f"Flow '{fid}' referenziert unbekanntes Ziel '{target}'.")
        if source in nodes and target in nodes:
            outgoing[source].append(fid)
            incoming[target].append(fid)

    starts = [nid for nid, typ in nodes.items() if typ == "startEvent"]
    ends = [nid for nid, typ in nodes.items() if typ == "endEvent"]
    if not starts:
        errors.append("Mindestens ein startEvent fehlt.")
    if not ends:
        errors.append("Mindestens ein endEvent fehlt.")

    for nid, typ in nodes.items():
        if typ == "startEvent":
            if incoming.get(nid):
                errors.append(f"Start-Event '{nid}' darf keine eingehenden Flows haben.")
            if not outgoing.get(nid):
                errors.append(f"Start-Event '{nid}' braucht einen ausgehenden Flow.")
        elif typ == "endEvent":
            if outgoing.get(nid):
                errors.append(f"End-Event '{nid}' darf keine ausgehenden Flows haben.")
            if not incoming.get(nid):
                errors.append(f"End-Event '{nid}' braucht einen eingehenden Flow.")
        else:
            if not incoming.get(nid):
                errors.append(f"Knoten '{nid}' braucht mindestens einen eingehenden Flow.")
            if not outgoing.get(nid):
                errors.append(f"Knoten '{nid}' braucht mindestens einen ausgehenden Flow.")

        if typ in {"exclusiveGateway", "inclusiveGateway"}:
            outgoing_ids = outgoing.get(nid, [])
            if len(outgoing_ids) >= 2:
                for fid in outgoing_ids:
                    flow = next((el for el in process.findall(q("sequenceFlow")) if el.attrib.get("id") == fid), None)
                    has_condition = flow is not None and flow.find(q("conditionExpression")) is not None
                    if not flows[fid][2] and not has_condition:
                        errors.append(f"Gateway-Flow '{fid}' von '{nid}' braucht Label oder Bedingung.")

    if starts and not errors:
        graph: dict[str, list[str]] = defaultdict(list)
        for _fid, (source, target, _label) in flows.items():
            graph[source].append(target)
        seen: set[str] = set()
        queue = deque(starts)
        while queue:
            node = queue.popleft()
            if node in seen:
                continue
            seen.add(node)
            queue.extend(graph.get(node, []))
        for node_id in nodes:
            if node_id not in seen:
                errors.append(f"Knoten '{node_id}' ist von keinem Start-Event erreichbar.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate generated BPMN XML against project baseline rules.")
    parser.add_argument("source", nargs="+", help="BPMN XML file(s)")
    args = parser.parse_args()

    failed = False
    for raw in args.source:
        path = Path(raw)
        errors = validate(path)
        if errors:
            failed = True
            for error in errors:
                print(f"ERROR {path}: {error}", file=sys.stderr)
        else:
            print(f"OK: {path} BPMN XML validates against project baseline rules.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
