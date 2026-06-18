# BPMN-Toolimportpruefung mit bpmn-moddle - 2026-06-15

## Zweck
Technische Importpruefung der aktuellen BPMN-Modell-XMLs und BPMN-Layout-XMLs.
Diese Pruefung ersetzt keine fachliche Abnahme durch den Prozessowner, schliesst
aber den technischen Restpunkt "BPMN-Werkzeugimport oder XSD-Pruefung" fuer die
geprueften Dateien.

## Werkzeug
- Werkzeug: `bpmn-moddle`
- Installation: temporaer unter `%TEMP%/prozessliste-bpmn-moddle-check`
- Pruefart: XML mit `moddle.fromXML(...)` importiert
- Ergebnislogik: Import erfolgreich, wenn keine Exception und 0 Warnungen

## Ergebnis
Alle geprueften Dateien importieren erfolgreich mit 0 Warnungen.

| Datei | Ergebnis | Warnungen | Prozesse | Diagramme |
|---|---:|---:|---:|---:|
| `prozessinventur/bpmn/xml/einkauf/MW-001-planungslauf-durchfuehren.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/xml/einkauf/EK-002-bedarfe-verteilen.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/xml/einkauf/EK-003-einkaufsmenge-festlegen.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/xml/einkauf/EK-004-anfragen-erstellen-und-versenden.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/xml/projekt/PRJ-001-projektablauf-bpmn.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/layout_xml/einkauf/MW-001-planungslauf-durchfuehren-layout.bpmn` | bestanden | 0 | 1 | 1 |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-001-bestellvorschlag-generieren-layout.bpmn` | bestanden | 0 | 1 | 1 |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-002-bedarfe-verteilen-layout.bpmn` | bestanden | 0 | 1 | 1 |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-003-einkaufsmenge-festlegen-layout.bpmn` | bestanden | 0 | 1 | 1 |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-004-anfragen-erstellen-und-versenden-layout.bpmn` | bestanden | 0 | 1 | 1 |
| `prozessinventur/bpmn/layout_xml/projekt/PRJ-001-projektablauf-bpmn-layout.bpmn` | bestanden | 0 | 1 | 1 |
| `prozessinventur/bpmn/xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.bpmn` | bestanden | 0 | 1 | 0 |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn` | bestanden | 0 | 1 | 1 |

## Bewertung
- Die Modell-XMLs sind technisch importierbar.
- Die Layout-XMLs enthalten jeweils eine importierbare BPMN-DI-Darstellung.
- Der technische Toolimport-Restpunkt ist fuer diese Dateien erledigt.
- EK-005 wurde nach fachlicher Aktualisierung zu `Menge in Anfrage` neu
  erzeugt; Modell-XML und Layout-XML importieren mit 0 Warnungen.
- EK-006 ist bisher nur als Modell-XML importgeprueft; Layout-XML, Optikpruefung
  und PDF-Zeichnung stehen noch aus.
- Fachliche Pruefung und Prozessvalidierung bleiben dort offen, wo sie in den
  Prozessdefinitionen als offen markiert sind.
