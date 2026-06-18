#!/usr/bin/env bash
set -euo pipefail

ZIP_FILE="Zusammenfassung_prozessdefinition_bpmn.zip"
WORKSPACE_DIR="workspace"

echo "=== BPMN-Projekttransformation startet ==="

if [ ! -f "${ZIP_FILE}" ]; then
  echo "FEHLER: ${ZIP_FILE} wurde nicht gefunden."
  exit 1
fi

rm -rf "${WORKSPACE_DIR}"
mkdir -p "${WORKSPACE_DIR}"

echo "=== Entpacke Projektbasis ==="
unzip -q "${ZIP_FILE}" -d "${WORKSPACE_DIR}"

mkdir -p "${WORKSPACE_DIR}/commands/codex"

cat > "${WORKSPACE_DIR}/commands/codex/prozessdefinition-bpmn-transform.md" <<'PROMPT'
# BPMN-Transformation

Die Datei

Zusammenfassung_prozessdefinition_bpmn.zip

ist die verbindliche und maßgebliche Ausgangsbasis der Transformation.

Pflichtvorgehen:

1. Analysiere die vollständig entpackte Projektstruktur.
2. Verwende ausschließlich die Inhalte der entpackten ZIP als Ausgangszustand.
3. Erzeuge keine neue Projektstruktur, wenn diese bereits existiert.
4. Erweitere vorhandene Dateien bevorzugt gegenüber Neuanlagen.
5. Bewahre sämtliche vorhandenen Inhalte.
6. Führe Änderungen ausschließlich inkrementell durch.
7. Dokumentiere alle Änderungen.

Transformationsziele:

- AGENTS.md erweitern
- CLAUDE.md erweitern

Verbindliche Phasen:

1. Prozessinventur
2. Prozessdefinition
3. Regelerhebung
4. BPMN-Modellierung
5. BPMN-Validierung
6. Diagrammgenerierung

Anforderungen:

- Nach Abschluss der Prozessinventur Einkauf beginnt die Prozessdefinition.
- Prozessdefinitionen werden interviewgestützt erhoben.
- Prozessregeln werden interviewgestützt erhoben.
- Übergreifende Regeln werden interviewgestützt erhoben.
- Jede Prozessdefinition liegt in einer eigenen Markdown-Datei vor.
- Jede Prozessdefinition enthält ausreichend Informationen zur automatischen BPMN-Erzeugung.
- BPMN 2.0 ist verbindlicher Standard.

Verzeichnisstruktur sicherstellen:

prozessinventur/
├── prozessdefinitionen/
├── regeln/
├── interviews/
├── bpmn/
├── templates/
└── referenz/

Prozessdefinitionen:

Jeder Prozess muss enthalten:

- Prozess-ID
- Name
- Ziel
- Trigger
- Vorbedingungen
- Nachbedingungen
- Rollen
- Aktivitäten
- Entscheidungen
- Ereignisse
- Eingaben
- Ausgaben
- Systeme
- KPIs
- Risiken
- Regelreferenzen

Pflichtabschnitte:

## BPMN-MD
## BPMN-XML
## Validierungsstatus

Regeln:

- Fachliche Regeln
- Technische Regeln
- Compliance-Regeln
- Freigaberegeln
- Ausnahmebehandlung

BPMN-Konventionen:

- Start Event
- End Event
- Intermediate Event
- Task
- User Task
- Service Task
- Exclusive Gateway
- Parallel Gateway
- Pool
- Lane
- Message Flow

Validierung:

- Jeder Prozess besitzt eine Definition.
- Jede Definition besitzt BPMN-MD.
- Jede Definition besitzt BPMN-XML.
- Jeder Prozess besitzt Regeln.
- BPMN ist BPMN-2.0-konform.

Ausführen:

python scripts/validate_process_definition_phase.py

Alle Fehler automatisch beheben.

Abschlussbericht erzeugen:

reports/prozessdefinition_transformation_report.md

mit:

- Übernommene Artefakte
- Erweiterte Artefakte
- Neu erzeugte Artefakte
- Offene Interviews
- BPMN-Readiness
- Offene Risiken

Die bereits vorhandenen Artefakte der ZIP gelten als Referenzimplementierung und dürfen nicht ersetzt, sondern nur erweitert werden.
PROMPT

echo "=== Starte Codex Transformation ==="

cd "${WORKSPACE_DIR}"

codex exec \
  --sandbox workspace-write \
  --ask-for-approval on-request \
  "$(cat commands/codex/prozessdefinition-bpmn-transform.md)"

echo "=== Transformation abgeschlossen ==="
