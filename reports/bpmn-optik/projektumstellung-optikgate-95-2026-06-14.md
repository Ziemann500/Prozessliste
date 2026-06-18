# Projektumstellung BPMN-Optikgate 9,5

Datum: 2026-06-14

## Entscheidung

Thomas hat die BPMN-Vorgehensweise angepasst:

1. Der Skill `$bpmn-optik-pruefer` darf erst enden, wenn eine Optikguete von mindestens 9,5/10 erreicht ist oder ein harter Blocker dokumentiert wurde.
2. Zuerst wird eine anzeigeunabhaengige BPMN-Modell-XML erzeugt.
3. Danach wird eine separate BPMN-Layout-XML mit BPMN-DI, Bounds, Waypoints und Label-Bounds erzeugt.
4. Nur diese Layout-XML kann nach erfolgreicher Pruefung mit mindestens 9,5/10 optisch freigegeben werden.

## Auswirkung auf bestehende Diagramme

Die bisher verbesserten PDF/PNG-Lesedarstellungen fuer MW-001, EK-001, EK-002 und EK-003 waren ein nuetzlicher Zwischenstand nach der alten 8,0-Regel.

Sie sind nach der neuen Regel nicht freigegeben:

| Prozess | Alter PDF/PNG-Score | Neuer Status |
|---|---:|---|
| MW-001 | 8.3/10 | Layout-XML 9,5 offen |
| EK-001 | 8.1/10 | Layout-XML 9,5 offen |
| EK-002 | 8.5/10 | Layout-XML 9,5 offen |
| EK-003 | 8.2/10 | Layout-XML 9,5 offen |

## Neuer Zielzustand

- Modell-XML: `prozessinventur/bpmn/xml/<abteilung>/<prozess-id>.bpmn`
- Layout-XML: `prozessinventur/bpmn/layout_xml/<abteilung>/<prozess-id>-layout.bpmn`
- Optikbericht: `reports/bpmn-optik/<prozess-id>.visual.md`
- Freigabestatus erst bei `layout_xml_95_geprueft`

## Naechster sinnvoller Schritt

Fuer MW-001, EK-001, EK-002 und EK-003 separate BPMN-DI-Layout-XMLs erzeugen, technisch validieren und mit `$bpmn-optik-pruefer` bis mindestens 9,5/10 optimieren.
