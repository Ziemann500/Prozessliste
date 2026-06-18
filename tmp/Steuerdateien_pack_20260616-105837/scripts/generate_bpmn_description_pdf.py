#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import re
import tempfile
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


REQUIRED_SECTIONS = [
    "Kurzdefinition",
    "BPMN-Abgrenzung",
    "Rollen und Lanes",
    "Aktivitaeten",
    "Entscheidungen und Gateways",
    "Varianten, Ausnahmen und Eskalationen",
    "Zeichnungspruefung",
    "Offene Fragen",
]

TASK_TYPES = {
    "task",
    "userTask",
    "manualTask",
    "serviceTask",
    "businessRuleTask",
    "sendTask",
    "receiveTask",
}

GATEWAY_TYPES = {"exclusiveGateway", "parallelGateway", "inclusiveGateway"}
EVENT_TYPES = {"startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent"}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end].strip()
    body = text[end + 4 :].lstrip()
    meta: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"')
    return meta, body


def parse_title(body: str, meta: dict[str, str]) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    name = meta.get("prozessname") or meta.get("id") or "BPMN-Prozess"
    return f"{name} - Prozessbeschreibung"


def split_sections(body: str) -> dict[str, str]:
    matches = list(re.finditer(r"^##\s+(.+?)\s*$", body, flags=re.MULTILINE))
    sections: dict[str, str] = {}
    for idx, match in enumerate(matches):
        name = match.group(1).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        sections[name] = body[start:end].strip()
    return sections


def clean_inline(text: str) -> str:
    text = text.replace("`", "")
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    return text.strip()


def bullets_from_section(section: str) -> list[str]:
    bullets: list[str] = []
    for line in section.splitlines():
        line = line.strip()
        if line.startswith("- "):
            bullets.append(clean_inline(line[2:]))
    return bullets


def table_from_section(section: str) -> tuple[list[str], list[list[str]]]:
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("|")]
    if len(lines) < 2:
        return [], []
    header = [clean_inline(cell) for cell in lines[0].strip("|").split("|")]
    rows: list[list[str]] = []
    for line in lines[2:]:
        cells = [clean_inline(cell) for cell in line.strip("|").split("|")]
        if len(cells) < len(header):
            cells += [""] * (len(header) - len(cells))
        rows.append(cells[: len(header)])
    return header, rows


def row_value(header: list[str], row: list[str], names: list[str]) -> str:
    lowered = {name.lower(): idx for idx, name in enumerate(header)}
    for name in names:
        idx = lowered.get(name.lower())
        if idx is not None and idx < len(row):
            return row[idx].strip()
    return ""


def paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(html.escape(text), style)


def bullet(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph("&bull; " + html.escape(text), style)


def compact_rows(header: list[str], rows: list[list[str]], kind: str) -> list[str]:
    result: list[str] = []
    for row in rows:
        if kind == "roles":
            role = row_value(header, row, ["Lane/Rolle"])
            responsibility = row_value(header, row, ["Verantwortung im Prozess"])
            owner = row_value(header, row, ["Owner?"])
            note = row_value(header, row, ["Bemerkung"])
            parts = [f"{role}: {responsibility}"]
            if owner:
                parts.append(f"Owner: {owner}")
            if note:
                parts.append(note)
            result.append(" | ".join(part for part in parts if part))
        elif kind == "activities":
            ident = row_value(header, row, ["ID"])
            activity = row_value(header, row, ["Aktivitaet"])
            lane = row_value(header, row, ["Lane/Rolle"])
            input_value = row_value(header, row, ["Input"])
            output = row_value(header, row, ["Output"])
            rules = row_value(header, row, ["Regel-Refs"])
            text = f"{ident} - {activity}"
            if lane:
                text += f" ({lane})"
            if input_value:
                text += f": Input {input_value}"
            if output:
                text += f"; Ergebnis {output}"
            if rules:
                text += f"; Regeln {rules}"
            result.append(text)
        elif kind == "gateways":
            ident = row_value(header, row, ["Gateway-ID"])
            question = row_value(header, row, ["Entscheidungsfrage"])
            lane = row_value(header, row, ["Lane/Rolle"])
            outputs = row_value(header, row, ["Ausgaenge"])
            rules = row_value(header, row, ["Regel-Refs"])
            text = f"{ident} - {question}"
            if lane:
                text += f" ({lane})"
            if outputs:
                text += f": {outputs}"
            if rules:
                text += f"; Regeln {rules}"
            result.append(text)
        elif kind == "variants":
            ident = row_value(header, row, ["ID"])
            case = row_value(header, row, ["Fall"])
            trigger = row_value(header, row, ["Trigger"])
            path = row_value(header, row, ["Ablaufpfad"])
            end = row_value(header, row, ["Endzustand"])
            text = f"{ident} - {case}"
            if trigger:
                text += f"; Trigger: {trigger}"
            if path:
                text += f"; Ablauf: {path}"
            if end:
                text += f"; Ende: {end}"
            result.append(text)
    return result


def rows_as_dicts(header: list[str], rows: list[list[str]]) -> list[dict[str, str]]:
    return [{header[idx].strip(): cell.strip() for idx, cell in enumerate(row)} for row in rows]


def get_any(row: dict[str, str], *names: str) -> str:
    lowered = {key.lower(): value for key, value in row.items()}
    for name in names:
        value = lowered.get(name.lower())
        if value:
            return value
    return ""


def parse_bpmn_tables(sections: dict[str, str]) -> tuple[dict[str, dict[str, str]], list[dict[str, str]]]:
    section = sections.get("BPMN-Notation", "")
    parts = re.split(r"^###\s+(.+?)\s*$", section, flags=re.MULTILINE)
    subsections: dict[str, str] = {}
    for idx in range(1, len(parts), 2):
        subsections[parts[idx].strip()] = parts[idx + 1].strip()

    element_header, element_rows = table_from_section(subsections.get("BPMN-Elemente", ""))
    flow_header, flow_rows = table_from_section(subsections.get("BPMN-Flows", ""))
    elements = {}
    for row in rows_as_dicts(element_header, element_rows):
        ident = get_any(row, "id")
        if ident:
            elements[ident] = row
    flows = rows_as_dicts(flow_header, flow_rows)
    return elements, flows


def activity_context(activity_rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    for row in activity_rows:
        ident = get_any(row, "ID")
        if ident:
            result[ident] = row
    return result


def build_step_text(
    step_no: int,
    element: dict[str, str],
    activity: dict[str, str] | None,
    incoming_label: str,
) -> str:
    name = get_any(element, "name")
    lane = get_any(element, "lane")
    rules = get_any(element, "regel_refs")
    description = get_any(element, "beschreibung")
    input_value = get_any(activity or {}, "Input")
    output_value = get_any(activity or {}, "Output")
    parts = [f"Schritt {step_no}: {name}."]
    if incoming_label:
        parts.append(f"Dieser Pfad gilt fuer: {incoming_label}.")
    if lane:
        parts.append(f"Verantwortlich ist {lane}.")
    if input_value:
        parts.append(f"Genutzt wird: {input_value}.")
    if description:
        parts.append(description.rstrip(".") + ".")
    if output_value:
        parts.append(f"Ergebnis dieses Schritts ist: {output_value}.")
    if rules:
        parts.append(f"Relevanter Regelverweis: {rules}.")
    return " ".join(parts)


def build_event_text(element: dict[str, str], incoming_label: str) -> str:
    name = get_any(element, "name")
    typ = get_any(element, "typ")
    lane = get_any(element, "lane")
    description = get_any(element, "beschreibung")
    if typ == "startEvent":
        text = f"Start: {name}."
    elif typ == "endEvent":
        text = f"Ende: {name}."
    else:
        text = f"Ereignis: {name}."
    if incoming_label:
        text += f" Pfad: {incoming_label}."
    if lane:
        text += f" Verantwortlich bzw. betroffen: {lane}."
    if description:
        text += f" {description.rstrip('.')}."
    return text


def flow_label(flow: dict[str, str]) -> str:
    label = get_any(flow, "label")
    condition = get_any(flow, "bedingung")
    if label and condition and label != condition:
        return f"{label} ({condition})"
    return label or condition


def build_decision_text(element: dict[str, str], outgoing: list[dict[str, str]], elements: dict[str, dict[str, str]]) -> str:
    name = get_any(element, "name")
    lane = get_any(element, "lane")
    rules = get_any(element, "regel_refs")
    text = f"Entscheidung: {name}"
    if lane:
        text += f" Verantwortlich ist {lane}."
    else:
        text += "."
    if rules:
        text += f" Regelverweis: {rules}."
    if outgoing:
        branches = []
        for flow in outgoing:
            target = get_any(flow, "nach")
            target_name = get_any(elements.get(target, {}), "name") or target
            branch = flow_label(flow) or "Pfad"
            branch += f" -> {target_name}"
            branches.append(branch)
        text += " Moegliche Ausgaenge: " + "; ".join(branches) + "."
    return text


def generate_step_by_step(sections: dict[str, str]) -> list[str]:
    elements, flows = parse_bpmn_tables(sections)
    if not elements or not flows:
        return []

    activity_header, activity_rows = table_from_section(sections.get("Aktivitaeten", ""))
    activity_by_id = activity_context(rows_as_dicts(activity_header, activity_rows))

    outgoing: dict[str, list[dict[str, str]]] = {}
    incoming_count: dict[str, int] = {}
    for flow in flows:
        source = get_any(flow, "von")
        target = get_any(flow, "nach")
        if source:
            outgoing.setdefault(source, []).append(flow)
        if target:
            incoming_count[target] = incoming_count.get(target, 0) + 1

    starts = [
        ident
        for ident, element in elements.items()
        if get_any(element, "typ") == "startEvent" or incoming_count.get(ident, 0) == 0
    ]
    if not starts:
        starts = [next(iter(elements.keys()))]

    result: list[str] = []
    visited_edges: set[tuple[str, str, str]] = set()
    step_no = 1

    def visit(node_id: str, incoming_label: str = "") -> None:
        nonlocal step_no
        element = elements.get(node_id)
        if not element:
            return
        typ = get_any(element, "typ")
        next_flows = outgoing.get(node_id, [])

        if typ in TASK_TYPES:
            result.append(build_step_text(step_no, element, activity_by_id.get(node_id), incoming_label))
            step_no += 1
        elif typ in GATEWAY_TYPES:
            result.append(build_decision_text(element, next_flows, elements))
        elif typ in EVENT_TYPES:
            result.append(build_event_text(element, incoming_label))
        else:
            name = get_any(element, "name") or node_id
            result.append(f"{name}.")

        for flow in next_flows:
            target = get_any(flow, "nach")
            edge_key = (node_id, target, get_any(flow, "id"))
            if not target or edge_key in visited_edges:
                continue
            visited_edges.add(edge_key)
            label = flow_label(flow)
            visit(target, label)

    for start in starts:
        visit(start)

    return result


def add_numbered_section(story: list, title: str, items: list[str], styles) -> None:
    if not items:
        return
    story.append(Paragraph(title, styles["Heading2"]))
    for idx, item in enumerate(items, start=1):
        story.append(Paragraph(f"{idx}. {html.escape(item)}", styles["Body"]))
    story.append(Spacer(1, 4 * mm))


def add_section(story: list, title: str, items: list[str], styles) -> None:
    if not items:
        return
    story.append(Paragraph(title, styles["Heading2"]))
    for item in items:
        story.append(bullet(item, styles["Body"]))
    story.append(Spacer(1, 4 * mm))


def add_table_summary(story: list, title: str, header: list[str], rows: list[list[str]], kind: str, styles) -> None:
    items = compact_rows(header, rows, kind)
    add_section(story, title, items, styles)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Seite {doc.page}")
    canvas.restoreState()


def build_description_pdf(md_path: Path, diagram_path: Path, temp_pdf: Path) -> None:
    meta, body = parse_frontmatter(read_text(md_path))
    sections = split_sections(body)
    title = parse_title(body, meta)
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="TitleMain",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=22,
            spaceAfter=6 * mm,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            spaceAfter=1.8 * mm,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Small",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8,
            leading=10,
            textColor=colors.HexColor("#444444"),
        )
    )

    doc = SimpleDocTemplate(
        str(temp_pdf),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
    )
    story: list = []
    story.append(Paragraph(title, styles["TitleMain"]))

    def table_text(value: str) -> Paragraph:
        wrapped = value.replace("/", "/ ")
        return Paragraph(html.escape(wrapped), styles["Small"])

    meta_rows = [
        [table_text("Feld"), table_text("Wert")],
        [table_text("Prozess-ID"), table_text(meta.get("id", ""))],
        [table_text("Abteilung"), table_text(meta.get("abteilung", ""))],
        [table_text("Prozessname"), table_text(meta.get("prozessname", ""))],
        [table_text("Definition-Status"), table_text(meta.get("definition_status", ""))],
        [table_text("Regel-Status"), table_text(meta.get("regel_status", ""))],
        [table_text("BPMN-Status"), table_text(meta.get("bpmn_status", ""))],
        [table_text("Quelle MD"), table_text(str(md_path.as_posix()))],
        [table_text("Zeichnung"), table_text(str(diagram_path.as_posix()))],
    ]
    table = Table(meta_rows, colWidths=[40 * mm, 130 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cccccc")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    story.append(table)
    story.append(Spacer(1, 6 * mm))

    story.append(Paragraph("Einordnung fuer Leser", styles["Heading2"]))
    intro = (
        "Dieses PDF erklaert den gezeichneten fachlichen Prozess fuer Leser, die nicht am Interview beteiligt waren. "
        "Die Beschreibung folgt dem BPMN-Ablauf Schritt fuer Schritt: Wer handelt, welche Daten oder Ereignisse genutzt werden, "
        "welches Ergebnis entsteht und welche Entscheidung den weiteren Pfad bestimmt. "
        "Detailregeln bleiben bewusst in der spaeteren Regeldatenbank; hier werden die fuer den Ablauf sichtbaren Regelverweise genannt."
    )
    story.append(paragraph(intro, styles["Body"]))
    story.append(Spacer(1, 3 * mm))

    add_section(story, "Zweck, Start, Ende und Ergebnis", bullets_from_section(sections.get("Kurzdefinition", "")), styles)
    add_section(story, "Prozessgrenze und Schnittstellen", bullets_from_section(sections.get("BPMN-Abgrenzung", "")), styles)

    header, rows = table_from_section(sections.get("Rollen und Lanes", ""))
    add_table_summary(story, "Rollen und Lanes", header, rows, "roles", styles)

    add_numbered_section(story, "Schritt-fuer-Schritt-Ablauf", generate_step_by_step(sections), styles)

    header, rows = table_from_section(sections.get("Aktivitaeten", ""))
    add_table_summary(story, "Aktivitaeten mit Input und Output", header, rows, "activities", styles)

    header, rows = table_from_section(sections.get("Entscheidungen und Gateways", ""))
    add_table_summary(story, "Entscheidungen und Regelverweise", header, rows, "gateways", styles)

    header, rows = table_from_section(sections.get("Varianten, Ausnahmen und Eskalationen", ""))
    add_table_summary(story, "Varianten, Ausnahmen und Eskalationen", header, rows, "variants", styles)

    add_section(story, "Technische Pruefstaende", bullets_from_section(sections.get("Zeichnungspruefung", "")), styles)
    add_section(story, "Offene Restfragen", bullets_from_section(sections.get("Offene Fragen", "")), styles)

    missing = [name for name in REQUIRED_SECTIONS if name not in sections]
    if missing:
        story.append(Paragraph("Hinweise zur MD-Struktur", styles["Heading2"]))
        story.append(bullet("Nicht gefundene Standardabschnitte: " + ", ".join(missing), styles["Body"]))
        story.append(Spacer(1, 4 * mm))

    story.append(PageBreak())
    story.append(Paragraph("BPMN-Zeichnung", styles["Heading2"]))
    story.append(
        paragraph(
            "Die folgenden angehaengten Seiten enthalten die zugehoerige BPMN-Zeichnung unveraendert aus der geprueften Zeichnungs-PDF.",
            styles["Body"],
        )
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


def merge_with_diagram(description_pdf: Path, diagram_pdf: Path, out_pdf: Path) -> None:
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError as exc:
        raise SystemExit("Python-Paket 'pypdf' fehlt. Installieren mit: python -m pip install pypdf") from exc

    writer = PdfWriter()
    for source in [description_pdf, diagram_pdf]:
        reader = PdfReader(str(source))
        for page in reader.pages:
            writer.add_page(page)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with out_pdf.open("wb") as fh:
        writer.write(fh)


def main() -> int:
    parser = argparse.ArgumentParser(description="Erzeugt ein Beschreibungs-PDF aus Prozessdefinitions-MD plus BPMN-Zeichnung.")
    parser.add_argument("process_md", type=Path)
    parser.add_argument("--diagram", required=True, type=Path, help="Gepruefte Zeichnungs-PDF")
    parser.add_argument("--out", required=True, type=Path, help="Ausgabe-PDF")
    args = parser.parse_args()

    if not args.process_md.exists():
        raise SystemExit(f"Prozessdefinitions-MD nicht gefunden: {args.process_md}")
    if not args.diagram.exists():
        raise SystemExit(f"Zeichnungs-PDF nicht gefunden: {args.diagram}")

    with tempfile.TemporaryDirectory() as tmpdir:
        desc_pdf = Path(tmpdir) / "beschreibung-text.pdf"
        build_description_pdf(args.process_md, args.diagram, desc_pdf)
        merge_with_diagram(desc_pdf, args.diagram, args.out)

    print(f"Beschreibungs-PDF erzeugt: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
