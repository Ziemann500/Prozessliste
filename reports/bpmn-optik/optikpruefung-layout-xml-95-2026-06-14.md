# BPMN-Optikpruefung Layout-XML 9,5

Datum: 2026-06-14

Skill: `$bpmn-optik-pruefer`

## Ergebnis

Alle vier vorhandenen Diagramme wurden als separate BPMN-DI-Layout-XML erzeugt, technisch gegen die Projekt-BPMN-Basisregeln validiert und statisch nach dem neuen Optik-Gate 9,5/10 geprueft.

Nach Hinweis von Thomas wurde die Pruefung erweitert: Pfeilanfang und Pfeilende muessen den sichtbaren Symbolrand treffen. Zusaetzlich darf kein sichtbarer Spalt zwischen Pfeil und Ereigniskreis bleiben. Ereignisse duerfen fuer lange Texte nicht verbreitert werden; sie bleiben quadratisch/kreisfoermig und erhalten separate `bpmndi:BPMNLabel`-Bounds.

Nach erneutem Hinweis zu MW-001 wurde die PDF-Darstellung nachkorrigiert: Sequenzfluss-Waypoints werden nun fuer Ereignisse, Gateway-Rauten und Aufgaben separat auf den sichtbaren Rand berechnet. Der PDF-Renderer zeichnet Linien unter den Symbolen und Pfeilspitzen anschliessend darueber, damit die Pfeilspitze sichtbar am Symbolrand anliegt und keine Render-Luecke am Kreis entsteht.

| Prozess | Layout-XML | Score | Status | Hinweise |
|---|---|---:|---|---|
| MW-001 | `prozessinventur/bpmn/layout_xml/einkauf/MW-001-planungslauf-durchfuehren-layout.bpmn` | 10.0/10 | bestanden | keine statischen Layoutprobleme |
| EK-001 | `prozessinventur/bpmn/layout_xml/einkauf/EK-001-bestellvorschlag-generieren-layout.bpmn` | 10.0/10 | bestanden | keine statischen Layoutprobleme |
| EK-002 | `prozessinventur/bpmn/layout_xml/einkauf/EK-002-bedarfe-verteilen-layout.bpmn` | 10.0/10 | bestanden | keine statischen Layoutprobleme |
| EK-003 | `prozessinventur/bpmn/layout_xml/einkauf/EK-003-einkaufsmenge-festlegen-layout.bpmn` | 9.6/10 | bestanden | eine Warnung: grosse Canvas |

## Erzeugte Ansichten

PDF-Ansichten:

- `prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-layout-95.pdf`
- `prozessinventur/bpmn/zeichnungen/einkauf/EK-001-bestellvorschlag-generieren-layout-95.pdf`
- `prozessinventur/bpmn/zeichnungen/einkauf/EK-002-bedarfe-verteilen-layout-95.pdf`
- `prozessinventur/bpmn/zeichnungen/einkauf/EK-003-einkaufsmenge-festlegen-layout-95.pdf`

SVG-Vorschauen:

- `reports/bpmn-optik/MW-001-planungslauf-durchfuehren-layout.no-gap.svg`
- `reports/bpmn-optik/EK-001-bestellvorschlag-generieren-layout.no-gap.svg`
- `reports/bpmn-optik/EK-002-bedarfe-verteilen-layout.no-gap.svg`
- `reports/bpmn-optik/EK-003-einkaufsmenge-festlegen-layout.no-gap.svg`

Ein Browser-Screenshot der lokalen SVG-Dateien war in dieser Umgebung durch die Browser-Sicherheitsrichtlinie fuer `file://`-URLs blockiert. Die Freigabe beruht daher auf der technischen BPMN-XML-Pruefung, der erzeugten SVG/PDF-Ansicht und der statischen DI-Pruefung.

## Noch offen

- Externer BPMN-Werkzeugimport oder offizielle BPMN-2.0-XSD-Pruefung fuer die Layout-XMLs ist noch nicht dokumentiert.
- EK-003 hat wegen der Breite eine Warnung `large_canvas`, erreicht aber mit 9.6/10 das vereinbarte 9,5-Gate.
