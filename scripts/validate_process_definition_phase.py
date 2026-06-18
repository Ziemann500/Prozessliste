#!/usr/bin/env python3
"""Validate process-definition phase structure for this repository."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "prozessinventur/referenz/phasenmodell.md",
    "prozessinventur/referenz/bpmn_konventionen.md",
    "prozessinventur/templates/prozess_definition_template.md",
    "prozessinventur/templates/prozessregel_template.md",
    "prozessinventur/templates/uebergreifende_regel_template.md",
    "commands/codex/prozessdefinition-bpmn-transform.md",
    "scripts/bpmn_from_process_md.py",
]
REQUIRED_SECTIONS = [
    "## Kurzdefinition",
    "## BPMN-Abgrenzung",
    "## Rollen und Lanes",
    "## Aktivitaeten",
    "## Entscheidungen und Gateways",
    "## Varianten, Ausnahmen und Eskalationen",
    "## Prozessregeln",
    "## BPMN-Notation",
    "### BPMN-Elemente",
    "### BPMN-Flows",
]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    result: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip('"').strip("'")
    return result


def validate_file_structure() -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required file: {rel}")
    return errors


def validate_department(department: str, require_bpmn_ready: bool) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    stats = {
        "definitions": 0,
        "not_started": 0,
        "in_interview": 0,
        "defined": 0,
        "bpmn_ready": 0,
        "bpmn_not_ready": 0,
    }
    base = ROOT / "prozessinventur" / "prozessdefinitionen" / department
    if not base.exists():
        errors.append(f"Missing definition directory: {base.relative_to(ROOT)}")
        return errors, stats
    files = sorted(p for p in base.glob("*.md") if p.name != "_index.md")
    if not files:
        if department == "lager":
            return errors, stats
        errors.append(f"No process definition files found for department: {department}")
        return errors, stats

    converter = ROOT / "scripts" / "bpmn_from_process_md.py"
    for path in files:
        stats["definitions"] += 1
        text = read(path)
        meta = parse_frontmatter(text)
        missing = [section for section in REQUIRED_SECTIONS if section not in text]
        if missing:
            errors.append(f"{path.relative_to(ROOT)} missing sections: {', '.join(missing)}")
        definition_status = meta.get("definition_status", "")
        bpmn_status = meta.get("bpmn_status", "")
        if definition_status == "nicht_begonnen":
            stats["not_started"] += 1
        elif definition_status == "im_interview":
            stats["in_interview"] += 1
        elif definition_status in {"definiert", "fachlich_geprueft"}:
            stats["defined"] += 1
        if bpmn_status in {"md_notation_bereit", "xml_generiert", "zeichnung_geprueft", "bpmn_bereit"}:
            stats["bpmn_ready"] += 1
            result = subprocess.run([sys.executable, str(converter), "--validate-only", str(path)], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if result.returncode != 0:
                errors.append(f"{path.relative_to(ROOT)} has bpmn_status {bpmn_status} but BPMN validation fails: {result.stderr.strip()}")
        else:
            stats["bpmn_not_ready"] += 1
            if require_bpmn_ready:
                errors.append(f"{path.relative_to(ROOT)} is not BPMN-ready (bpmn_status={bpmn_status or 'missing'}).")
    return errors, stats


def validate_phase_status(department: str) -> list[str]:
    path = ROOT / "prozessinventur" / "state" / "phase_status.json"
    if not path.exists():
        return ["Missing phase_status.json"]
    try:
        data = json.loads(read(path))
    except json.JSONDecodeError as exc:
        return [f"phase_status.json is not valid JSON: {exc}"]
    if department not in data.get("departments", {}):
        return [f"phase_status.json has no department entry for {department}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate process-definition phase structure.")
    parser.add_argument("--department", choices=["einkauf", "lager"], default="einkauf")
    parser.add_argument("--require-bpmn-ready", action="store_true")
    args = parser.parse_args()

    errors: list[str] = []
    errors.extend(validate_file_structure())
    errors.extend(validate_phase_status(args.department))
    dept_errors, stats = validate_department(args.department, args.require_bpmn_ready)
    errors.extend(dept_errors)

    print("Process-definition phase validation")
    print(f"Department: {args.department}")
    for key, value in stats.items():
        print(f"{key}: {value}")

    if errors:
        print("\nErrors:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("OK: structure validates.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
