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
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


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

TERM_DEFINITIONS = [
    (
        "0M bis 6M",
        "Monatsspalten im Bestellvorschlag. 0M steht fuer sofort bzw. aktuellen Bedarf; 1M bis 6M zeigen Bedarf in den naechsten sechs Monaten.",
    ),
    (
        "Allzeitbedarf",
        "die gesamte Bedarfssicht ohne Begrenzung auf die einzelnen Monatsspalten 0M bis 6M.",
    ),
    (
        "Planungslauf",
        "ein ERP-Lauf, der aus Bestaenden, Auftraegen und geplanten Zugaengen neue Materialbedarfe berechnet.",
    ),
    (
        "Bedarfsspalten",
        "Spalten im Bestellvorschlag, die zeigen, zu welchem Zeitraum Material benoetigt wird.",
    ),
    (
        "Bedarfsposition",
        "eine einzelne Zeile mit Materialbedarf, die vom Einkauf weiterbearbeitet werden kann.",
    ),
    (
        "Bedarfsergebnis",
        "das Ergebnis des Planungslaufs. Es zeigt, welche Artikel voraussichtlich beschafft werden muessen.",
    ),
    (
        "Navision",
        "das bisherige ERP-System. Dort werden unter anderem Artikel, Lieferanten, Anfragen, Bestellungen, Preise und Liefertermine gefuehrt.",
    ),
    (
        "ERP",
        "das zentrale Unternehmenssystem fuer Stammdaten und kaufmaennische Ablaeufe wie Einkauf, Bestand, Auftraege und Rechnungen.",
    ),
    (
        "Bestellvorschlag",
        "eine Arbeitsliste mit Materialbedarfen. Der Einkauf prueft daraus, ob bestellt, angefragt oder anderweitig geklaert werden muss.",
    ),
    (
        "Anfrage",
        "eine Bitte an einen Lieferanten, Preis, Menge und Liefertermin fuer einen Artikel anzubieten.",
    ),
    (
        "Angebot",
        "die Antwort eines Lieferanten auf eine Anfrage, zum Beispiel mit Preis, Lieferzeit und gueltiger Menge.",
    ),
    (
        "Auftragsbestaetigung",
        "die Bestaetigung des Lieferanten zu einer Bestellung. Sie enthaelt typischerweise Preis, Menge und Liefertermin.",
    ),
    (
        "AB",
        "Abkuerzung fuer Auftragsbestaetigung, also die Lieferantenbestaetigung zu einer Bestellung.",
    ),
    (
        "AB-Anmahnung",
        "eine Erinnerung an den Lieferanten, weil zu einer Bestellung noch keine Auftragsbestaetigung vorliegt.",
    ),
    (
        "Fehlteil",
        "Material, das fuer Fertigung, Projekt oder Verkauf benoetigt wird, aber zum benoetigten Zeitpunkt nicht verfuegbar ist.",
    ),
    (
        "Fehlteilemanagement",
        "die geregelte Bearbeitung kritischer Materialengpaesse und der daraus folgenden Massnahmen.",
    ),
    (
        "Reservierung",
        "eine systemische Zuordnung von Material oder zukuenftigem Zugang zu einem konkreten Bedarf, zum Beispiel Fertigung oder Verkauf.",
    ),
    (
        "Reservierungen",
        "systemische Zuordnungen von Material oder zukuenftigem Zugang zu konkreten Bedarfen, zum Beispiel Fertigung oder Verkauf.",
    ),
    (
        "Reservierungsposten",
        "der einzelne ERP-Datensatz, der eine solche Materialzuordnung abbildet.",
    ),
    (
        "Kreditor",
        "der ERP-Begriff fuer einen Lieferanten, von dem das Unternehmen Waren oder Leistungen einkauft.",
    ),
    (
        "Lieferant",
        "ein externes Unternehmen, von dem Material oder Leistungen bezogen werden.",
    ),
    (
        "Hersteller",
        "das Unternehmen, das einen Artikel produziert. Es muss nicht identisch mit dem Lieferanten sein.",
    ),
    (
        "Vertragsdistributor",
        "ein vom Hersteller autorisierter Lieferant oder Haendler fuer dessen Produkte.",
    ),
    (
        "Lieferantenmatrix",
        "eine Zuordnung, welche Lieferanten fuer welche Hersteller oder Artikelgruppen genutzt werden sollen.",
    ),
    (
        "MOQ",
        "Mindestbestellmenge. Unterhalb dieser Menge nimmt der Lieferant eine Bestellung meist nicht an.",
    ),
    (
        "VPE",
        "Verpackungseinheit. Sie beschreibt, in welchen Mengenschritten ein Artikel geliefert wird.",
    ),
    (
        "Wiederbeschaffungszeit",
        "die erwartete Zeit, bis ein Artikel nach Bestellung wieder verfuegbar ist.",
    ),
    (
        "GL",
        "Geschaeftsleitung.",
    ),
    (
        "CWA",
        "eine interne Anwendung bzw. ein interner Workflow, der in diesen Prozessbeschreibungen als Arbeitssystem genannt sein kann.",
    ),
    (
        "Import",
        "die systemgestuetzte Uebernahme strukturierter Daten, zum Beispiel aus einer Excel-Datei.",
    ),
    (
        "Excel",
        "eine strukturierte Tabellendatei. In einigen Prozessen kann sie automatisch importiert werden.",
    ),
    (
        "Anfragehaken",
        "ein Kennzeichen in Navision, dass eine Bedarfsposition fuer eine Lieferantenanfrage vorgesehen ist.",
    ),
    (
        "Sendehaken",
        "ein Kennzeichen in Navision, ob eine Anfrage bereits versendet wurde.",
    ),
    (
        "Rahmenmenge",
        "eine bereits vereinbarte oder offene Menge aus einer Rahmenbestellung, die noch abgerufen werden kann.",
    ),
    (
        "Rahmenbestellung",
        "eine Bestellung oder Vereinbarung ueber eine groessere Menge, aus der spaeter Teilmengen abgerufen werden.",
    ),
    (
        "Broker",
        "ein nicht regulaerer Beschaffungskanal, der genutzt werden kann, wenn Material ueber Standardlieferanten nicht verfuegbar ist.",
    ),
    (
        "Nachtlauf",
        "eine automatisch ueber Nacht laufende ERP-Funktion.",
    ),
    (
        "Routine",
        "eine manuell gestartete oder automatische Systemfunktion, die mehrere Arbeitsschritte technisch unterstuetzt.",
    ),
    (
        "Preisdatenbank",
        "die Datenbasis in Navision, in der Einkaufspreise, Preisstaffeln und Lieferkonditionen gespeichert werden.",
    ),
]

READABILITY_REPLACEMENTS = [
    (
        r"\bBedarfsspalten\s+0M bis 6M\b",
        "Monatsspalten fuer aktuelle und zukuenftige Materialbedarfe bis sechs Monate im Voraus",
    ),
    (
        r"\bSpalten\s+0M bis 6M\b",
        "Monatsspalten fuer aktuelle und zukuenftige Materialbedarfe bis sechs Monate im Voraus",
    ),
    (
        r"\b0M bis 6M\b",
        "0M bis 6M (Monatsspalten: 0M = aktueller bzw. sofortiger Bedarf; 1M bis 6M = Bedarf in den kommenden sechs Monaten)",
    ),
    (
        r"\bAllzeitbedarf\b",
        "Allzeitbedarf (gesamter Bedarf ohne Begrenzung auf die Monatsspalten)",
    ),
    (
        r"\bBedarfsspalten\b",
        "Bedarfsspalten (Monatsspalten zur zeitlichen Bedarfssicht)",
    ),
    (
        r"\bBedarfspositionen\b",
        "Bedarfspositionen (einzelne Materialbedarfszeilen)",
    ),
    (
        r"\bBedarfsposition\b",
        "Bedarfsposition (einzelne Materialbedarfszeile)",
    ),
    (
        r"\bBedarfsergebnis\b",
        "Bedarfsergebnis (berechnete Materialbedarfe)",
    ),
    (
        r"\bPlanungslauf\b",
        "Planungslauf (ERP-Berechnung der Materialbedarfe)",
    ),
    (
        r"\bAnfragehaken\b",
        "Anfragehaken (Kennzeichen in Navision, dass die Position angefragt werden soll)",
    ),
    (
        r"\bSendehaken\b",
        "Sendehaken (Kennzeichen in Navision, ob eine Anfrage bereits versendet wurde)",
    ),
    (
        r"\bRahmenmenge\b",
        "Rahmenmenge (noch nutzbare Menge aus einer Einkaufsvereinbarung)",
    ),
    (
        r"\bRahmenbestellung\b",
        "Rahmenbestellung (Bestellung oder Vereinbarung mit spaeteren Teilabrufen)",
    ),
    (
        r"\bNummernabgleich\b",
        "Nummernabgleich (Vergleich eindeutiger Bedarfs- oder Positionsnummern)",
    ),
    (
        r"\bBroker\b",
        "Broker (alternativer Beschaffungskanal ausserhalb der normalen Lieferanten)",
    ),
    (
        r"\bBrokerausnahme\b",
        "Brokerausnahme (Sonderfall mit alternativem Beschaffungskanal ausserhalb der normalen Lieferanten)",
    ),
    (
        r"\bBrokerbezug\b",
        "Brokerbezug (Bezug ueber einen alternativen Beschaffungskanal ausserhalb der normalen Lieferanten)",
    ),
    (
        r"\bNachtlauf\b",
        "Nachtlauf (automatische ERP-Funktion ueber Nacht)",
    ),
    (
        r"\bRoutine\b",
        "Routine (Systemfunktion oder festgelegter Ablauf)",
    ),
    (
        r"\bRoutinen\b",
        "Routinen (Systemfunktionen oder festgelegte Ablaeufe)",
    ),
    (
        r"\bPreisdatenbank\b",
        "Preisdatenbank (Navision-Datenbasis fuer Einkaufspreise und Preisstaffeln)",
    ),
    (
        r"\bReservierungen\b",
        "Reservierungen (systemische Zuordnungen von Material zu konkreten Bedarfen)",
    ),
    (
        r"\bReservierung\b",
        "Reservierung (systemische Zuordnung von Material zu einem konkreten Bedarf)",
    ),
]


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
    if meta.get("prozessname"):
        return meta["prozessname"].strip()
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip().replace(" - Prozessdefinition", "")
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


def make_readable(text: str) -> str:
    readable = clean_inline(text)
    for pattern, replacement in READABILITY_REPLACEMENTS:
        readable = re.sub(pattern, replacement, readable)
    readable = re.sub(r"\s+", " ", readable).strip()
    return readable


def sentence_from_bullet(text: str) -> str | None:
    text = clean_inline(text)
    if not text:
        return None
    if text.startswith("Zweck: aus Inventurquelle"):
        return None
    replacements = [
        ("Zweck:", "Der Zweck ist:"),
        ("Startpunkt / Start-Event:", "Ausloeser:"),
        ("Endpunkt(e) / End-Event(s):", "Ende:"),
        ("Ergebnis / fachlicher Output:", "Das Ergebnis ist:"),
        ("Prozessgrenze Start:", "Start:"),
        ("Prozessgrenze Ende:", "Ende:"),
        ("Vorprozess(e):", "Vorher kommen:"),
        ("Folgeprozess(e):", "Danach folgen:"),
    ]
    for old, new in replacements:
        if text.startswith(old):
            rest = text[len(old):].strip()
            return f"{new} {rest}"
    if text.startswith(("In Scope:", "Out of Scope:", "Externe Pools / Partner:", "Nachrichtenfluesse:")):
        return None
    return text


def all_source_text(meta: dict[str, str], body: str) -> str:
    return "\n".join(list(meta.values()) + [body])


def first_matching_bullets(section: str, prefixes: list[str]) -> list[str]:
    result: list[str] = []
    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("- "):
            continue
        value = clean_inline(line[2:])
        for prefix in prefixes:
            if value.startswith(prefix):
                result.append(value[len(prefix) :].strip())
                break
    return result


def detected_terms(text: str) -> list[str]:
    lowered = text.lower()
    result: list[str] = []
    for term, definition in TERM_DEFINITIONS:
        pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
            result.append(f"{term}: {definition}")
    return result[:16]


def external_intro(process_name: str) -> list[str]:
    return [
        f"Diese Beschreibung erklaert den Prozess '{process_name}' so, dass er auch ohne internes Vorwissen nachvollziehbar ist.",
        "Boening arbeitet in den beschriebenen Ablaeufen mit Rollen wie Einkauf, Produktion, Projektierung, Vertrieb und Lager sowie mit dem ERP-System Navision.",
        "Die BPMN-Zeichnung zeigt den Ablauf grafisch. Dieses Dokument beschreibt denselben Ablauf in normaler Sprache und erklaert die wichtigsten internen Begriffe.",
    ]


def friendly_overview(sections: dict[str, str]) -> list[str]:
    kurz = sections.get("Kurzdefinition", "")
    abgrenzung = sections.get("BPMN-Abgrenzung", "")
    purpose = first_matching_bullets(kurz, ["Zweck:"])
    start = first_matching_bullets(kurz + "\n" + abgrenzung, ["Startpunkt / Start-Event:", "Prozessgrenze Start:"])
    result = first_matching_bullets(kurz, ["Ergebnis / fachlicher Output:"])
    end = first_matching_bullets(kurz + "\n" + abgrenzung, ["Endpunkt(e) / End-Event(s):", "Prozessgrenze Ende:"])

    items: list[str] = []
    if purpose:
        items.append(f"Worum es fachlich geht: {purpose[0]}")
    if start:
        items.append(f"Der Startausloeser ist: {start[0]}")
    if result:
        items.append(f"Am Ende soll vorliegen: {result[0]}")
    elif end:
        items.append(f"Der Prozess ist beendet, wenn {end[0]}")
    if end and (not result or end[0] != result[0]):
        items.append(f"Der definierte Endpunkt ist: {end[0]}")
    return items


def process_frame(sections: dict[str, str]) -> list[str]:
    kurz = sections.get("Kurzdefinition", "")
    abgrenzung = sections.get("BPMN-Abgrenzung", "")
    activities = sections.get("Aktivitaeten", "")
    data_objects = sections.get("Datenobjekte, Systeme und Nachrichten", "")

    trigger = first_matching_bullets(kurz + "\n" + abgrenzung, ["Startpunkt / Start-Event:", "Prozessgrenze Start:"])
    output = first_matching_bullets(kurz, ["Ergebnis / fachlicher Output:"])
    if not output:
        output = first_matching_bullets(kurz + "\n" + abgrenzung, ["Endpunkt(e) / End-Event(s):", "Prozessgrenze Ende:"])

    inputs: list[str] = []
    header, rows = table_from_section(activities)
    for row in rows:
        value = row_value(header, row, ["Input"])
        if value and value not in inputs:
            inputs.append(value)
        if len(inputs) >= 3:
            break

    if not inputs:
        header, rows = table_from_section(data_objects)
        for row in rows:
            typ = row_value(header, row, ["Typ"])
            name = row_value(header, row, ["Name"])
            if typ.lower() == "datenobjekt" and name and name not in inputs:
                inputs.append(name)
            if len(inputs) >= 3:
                break

    items: list[str] = []
    items.append(f"Trigger / Ausloeser: {trigger[0] if trigger else 'nicht eindeutig dokumentiert.'}")
    items.append(f"Input / benoetigte Eingaben: {'; '.join(inputs) if inputs else 'nicht eindeutig dokumentiert.'}")
    items.append(f"Output / Ergebnis: {output[0] if output else 'nicht eindeutig dokumentiert.'}")
    return items


def bullets_from_section(section: str) -> list[str]:
    bullets: list[str] = []
    for line in section.splitlines():
        line = line.strip()
        if line.startswith("- "):
            sentence = sentence_from_bullet(line[2:])
            if sentence:
                bullets.append(sentence)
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
    return Paragraph(html.escape(make_readable(text)), style)


def raw_paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(html.escape(clean_inline(text)), style)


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
    description = get_any(element, "beschreibung")
    input_value = get_any(activity or {}, "Input")
    output_value = get_any(activity or {}, "Output")
    typ = get_any(element, "typ")
    actor = "Das System" if typ == "serviceTask" else lane or "Die zustaendige Rolle"
    parts = [f"{step_no}. {actor}: {name}."]
    if incoming_label:
        parts.append(f"Dieser Schritt wird ausgefuehrt, wenn der vorherige Pfad '{incoming_label}' zutrifft.")
    if lane and typ == "serviceTask":
        parts.append(f"Die ausfuehrende Systemfunktion ist {lane}.")
    elif lane:
        parts.append(f"Die Verantwortung liegt bei {lane}.")
    if input_value:
        parts.append(f"Als Eingabe wird genutzt: {input_value}.")
    if description:
        parts.append(description.rstrip(".") + ".")
    if output_value:
        parts.append(f"Ergebnis dieses Schritts ist: {output_value}.")
    return " ".join(parts)


def build_event_text(element: dict[str, str], incoming_label: str) -> str:
    name = get_any(element, "name")
    typ = get_any(element, "typ")
    lane = get_any(element, "lane")
    description = get_any(element, "beschreibung")
    if typ == "startEvent":
        text = f"Der Prozess beginnt mit: {name}."
    elif typ == "endEvent":
        text = f"Der Prozess endet mit: {name}."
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
    text = f"Entscheidung: {name}."
    if lane:
        text += f" Die Entscheidung wird durch {lane} verantwortet."
    if outgoing:
        branches = []
        for flow in outgoing:
            target = get_any(flow, "nach")
            target_name = get_any(elements.get(target, {}), "name") or target
            branch = flow_label(flow) or "Pfad"
            branch += f" fuehrt zu '{target_name}'"
            branches.append(branch)
        text += " Die moeglichen Ergebnisse sind: " + "; ".join(branches) + "."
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
        story.append(paragraph(item, styles["Body"]))
    story.append(Spacer(1, 4 * mm))


def add_section(story: list, title: str, items: list[str], styles, transform: bool = True) -> None:
    if not items:
        return
    story.append(Paragraph(title, styles["Heading2"]))
    for item in items:
        story.append(paragraph(item, styles["Body"]) if transform else raw_paragraph(item, styles["Body"]))
    story.append(Spacer(1, 4 * mm))


def simple_list_from_table(section: str, key_columns: list[str]) -> list[str]:
    header, rows = table_from_section(section)
    result: list[str] = []
    for row in rows:
        parts = [row_value(header, row, [col]) for col in key_columns]
        text = ". ".join(part.rstrip(".") for part in parts if part)
        if text:
            result.append(text + ".")
    return result


def role_explanations(section: str) -> list[str]:
    header, rows = table_from_section(section)
    result: list[str] = []
    for row in rows:
        role = row_value(header, row, ["Lane/Rolle", "Rolle"])
        responsibility = row_value(header, row, ["Verantwortung im Prozess", "Verantwortung"])
        if not role:
            continue
        if responsibility:
            result.append(f"{role}: {responsibility.rstrip('.')}.")
        else:
            result.append(f"{role}: ist am Prozess beteiligt.")
    return result


def exception_explanations(section: str) -> list[str]:
    header, rows = table_from_section(section)
    result: list[str] = []
    for row in rows:
        case = row_value(header, row, ["Fall", "Variante", "Ausnahme"])
        path = row_value(header, row, ["Ablaufpfad", "Ablauf", "Reaktion"])
        end = row_value(header, row, ["Endzustand", "Ergebnis"])
        parts = []
        if case:
            parts.append(f"Wenn {case.rstrip('.')}")
        if path:
            parts.append(f"dann gilt: {path.rstrip('.')}")
        if end:
            parts.append(f"Ergebnis: {end.rstrip('.')}")
        if parts:
            result.append(". ".join(parts) + ".")
    return result


def open_points(sections: dict[str, str]) -> list[str]:
    result: list[str] = []
    for title, section in sections.items():
        title_lower = title.lower()
        if not any(token in title_lower for token in ("offen", "frage", "klaerstand")):
            continue
        for line in section.splitlines():
            line = line.strip()
            if line.startswith("- "):
                value = clean_inline(line[2:])
                if value and value.lower() not in {"keine", "keine offenen fragen"}:
                    result.append(value)
    return result


def classify_open_points(points: list[str]) -> dict[str, list[str]]:
    categories = {
        "Echte offene Fragen": [],
        "Bereits entschieden oder bewusst abgegrenzt": [],
        "Spaetere Regeldatenbank": [],
    }
    for point in points:
        lowered = point.lower()
        if any(
            marker in lowered
            for marker in (
                "spaetere regeldatenbank",
                "detailregeln",
                "detailfrage",
                "detailgrad",
                "detailkriterien",
                "regeldatenbank",
                "drilldown",
            )
        ):
            categories["Spaetere Regeldatenbank"].append(point)
        elif any(
            marker in lowered
            for marker in (
                "geklaert",
                "bewusst nicht weiter offen",
                "bewusst entschieden",
                "keine zentrale offene muss-frage",
                "keine muss-frage",
                "keine offene frage mehr",
                "keine zentrale offene",
                "bewusst modelliert",
                "nicht als eigener bpmn-pfad benoetigt",
                "fuer diese inventurstufe nicht benoetigt",
                "nicht benoetigt",
                "keine separate",
                "dokumentierte ausnahme reicht",
                "kein blocker",
            )
        ):
            categories["Bereits entschieden oder bewusst abgegrenzt"].append(point)
        else:
            categories["Echte offene Fragen"].append(point)
    return categories


def add_clarification_sections(story: list, sections: dict[str, str], styles) -> None:
    classified = classify_open_points(open_points(sections))
    if not any(classified.values()):
        return
    story.append(Paragraph("Klaerstand", styles["Heading2"]))
    explanation = (
        "Die folgenden Punkte sind getrennt, damit echte offene Fragen nicht mit bereits geklaerten "
        "Entscheidungen oder spaeteren Detailregeln vermischt werden."
    )
    story.append(paragraph(explanation, styles["Body"]))
    for title, items in classified.items():
        if items:
            story.append(Paragraph(title, styles["Heading3"]))
            for item in items:
                story.append(paragraph(item, styles["Body"]))
    story.append(Spacer(1, 4 * mm))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Seite {doc.page}")
    canvas.restoreState()


def build_description_pdf(md_path: Path, diagram_path: Path, temp_pdf: Path) -> None:
    meta, body = parse_frontmatter(read_text(md_path))
    sections = split_sections(body)
    process_name = meta.get("prozessname") or parse_title(body, meta)
    process_id = meta.get("id", "").strip()
    title = f"{process_id} - {process_name}" if process_id else process_name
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

    story.append(paragraph("Verstaendliche Prozessbeschreibung fuer Leser ohne internes Vorwissen.", styles["Body"]))
    if diagram_path:
        story.append(paragraph("Zugehoerige Zeichnung: gleichnamige BPMN-PDF im Zeichnungsordner des Projekts.", styles["Small"]))
    story.append(Spacer(1, 3 * mm))

    add_section(story, "Einordnung fuer externe Leser", external_intro(process_name), styles)
    add_section(story, "Prozessrahmen: Trigger, Input und Output", process_frame(sections), styles)
    add_section(story, "Kurzueberblick", friendly_overview(sections), styles)
    add_section(story, "Wichtige Begriffe", detected_terms(all_source_text(meta, body)), styles, transform=False)
    add_section(story, "Start, Ende und Abgrenzung", bullets_from_section(sections.get("BPMN-Abgrenzung", "")), styles)
    add_section(story, "Beteiligte Rollen", role_explanations(sections.get("Rollen und Lanes", "")), styles)
    add_numbered_section(story, "Ablauf Schritt fuer Schritt", generate_step_by_step(sections), styles)
    add_section(
        story,
        "Entscheidungen, Varianten und Sonderfaelle",
        exception_explanations(sections.get("Varianten, Ausnahmen und Eskalationen", "")),
        styles,
    )
    add_clarification_sections(story, sections, styles)
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


def main() -> int:
    parser = argparse.ArgumentParser(description="Erzeugt ein sehr verstaendliches Prozess-Beschreibungs-PDF.")
    parser.add_argument("process_md", type=Path)
    parser.add_argument("--diagram", required=True, type=Path, help="Gepruefte Zeichnungs-PDF")
    parser.add_argument("--out", required=True, type=Path, help="Ausgabe-PDF")
    args = parser.parse_args()

    if not args.process_md.exists():
        raise SystemExit(f"Prozessdefinitions-MD nicht gefunden: {args.process_md}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    build_description_pdf(args.process_md, args.diagram, args.out)

    print(f"Beschreibungs-PDF erzeugt: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
