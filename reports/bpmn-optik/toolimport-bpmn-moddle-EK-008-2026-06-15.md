# BPMN-Toolimport mit bpmn-moddle - EK-008

Datum: 2026-06-15
Letzte Nachpruefung nach Reservierungslogik-Korrektur: 2026-06-15

## Gepruefte Dateien

| Datei | Warnungen | Prozesse | Diagramme | Ergebnis |
|---|---:|---:|---:|---|
| `prozessinventur/bpmn/xml/einkauf/EK-008-auftragsbestaetigung-pflegen.bpmn` | 0 | 1 | 0 | bestanden |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-008-auftragsbestaetigung-pflegen-layout.bpmn` | 0 | 1 | 1 | bestanden |

## Bewertung

Beide EK-008-XML-Dateien wurden erfolgreich mit `bpmn-moddle` importiert.
Die Modell-XML enthaelt bewusst kein Diagramm. Die Layout-XML enthaelt ein
Diagramm mit BPMN-DI.
Die Reservierungslogik-Korrektur ist enthalten: Bei betroffener Reservierung
werden Produktionsleiter oder Projektleiter sowie Einkaeufer informiert; ohne
betroffene Reservierung wird bei Preis-, Mengen- oder Terminabweichung der
Einkaeufer informiert.
