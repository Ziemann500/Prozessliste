# BPMN-Toolimport mit bpmn-moddle - EK-007

Datum: 2026-06-15
Letzte Nachpruefung nach Rollen-, Lesbarkeits-, Versandweg-, Lieferantenpfad- und Abbruchpfadkorrektur: 2026-06-15

## Gepruefte Dateien

| Datei | Warnungen | Prozesse | Diagramme | Ergebnis |
|---|---:|---:|---:|---|
| `prozessinventur/bpmn/xml/einkauf/EK-007-sonderbestellung-durchfuehren.bpmn` | 0 | 1 | 0 | bestanden |
| `prozessinventur/bpmn/layout_xml/einkauf/EK-007-sonderbestellung-durchfuehren-layout.bpmn` | 0 | 1 | 1 | bestanden |

## Bewertung

Beide EK-007-XML-Dateien wurden erfolgreich mit `bpmn-moddle` importiert.
Die Modell-XML enthaelt bewusst kein Diagramm. Die Layout-XML enthaelt ein
Diagramm mit BPMN-DI.
Die Rollenkorrektur ist enthalten: `Sonderbestellung senden` ist keine
Systemroutine-Lane mehr, sondern wird durch die Einkaufsrolle initiiert.
Die Versandwegkorrektur ist in den Prozess- und Regelartefakten enthalten:
Versand erfolgt per Navision-Mailroutine oder als Webbestellung.
Die Lieferantenpfadkorrektur ist enthalten: Wenn der Lieferant nicht vorhanden
oder nicht verwendbar ist, wird der Lieferant angelegt.
Die Abbruchpfadkorrektur ist enthalten: Wenn die CWA-Bedarfsmeldung
unvollstaendig oder nicht bestellfaehig ist, wird der Vorgang abgebrochen und
beendet; der Artikel muss neu beantragt werden.
