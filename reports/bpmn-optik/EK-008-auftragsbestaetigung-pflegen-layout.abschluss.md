# BPMN-Optikpruefung

Status: bestanden
Score: 10.0/10
Qualitaets-Gate 9,5/10: erreicht

## Gepruefte Dateien

- BPMN-Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-008-auftragsbestaetigung-pflegen.bpmn`
- BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-008-auftragsbestaetigung-pflegen-layout.bpmn`
- SVG-Vorschau: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.svg`
- PDF-Ansicht: `prozessinventur/bpmn/zeichnungen/einkauf/EK-008-auftragsbestaetigung-pflegen-layout-95.pdf`
- Pruefbericht Markdown: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.visual.md`

## Pruefmethode

- Statische DI-Pruefung mit `$bpmn-optik-pruefer`
- PDF-Rendering mit `scripts/render_bpmn_xml_to_pdf.py`
- Visuelle Kontrolle der gerenderten PDF-Seite
- BPMN-Toolimport mit `bpmn-moddle`

## Ergebnis

- Keine statischen Layoutprobleme.
- Keine leeren oder irrefuehrenden Lanes.
- Keine Kantenkreuzungen oder Kanten durch Shapes.
- Reservierungslogik korrigiert: Bei Preis-, Mengen- oder Terminabweichung wird geprueft, ob eine Reservierung betroffen ist.
- Bei betroffener Reservierung werden Produktionsleiter bei Fertigungsauftrag oder Projektleiter bei Verkaufsauftrag sowie immer der Einkaeufer informiert.
- Ohne betroffene Reservierung wird bei Preis-, Mengen- oder Terminabweichung der Einkaeufer informiert.
- Modell-XML: 0 Warnungen, 1 Prozess, 0 Diagramme.
- Layout-XML: 0 Warnungen, 1 Prozess, 1 Diagramm.

## Resthinweise

- Fachliche Validierung mit konkretem AB-Beispiel steht noch aus.
- Detailregeln zur Bewertung von Preis-, Mengen- und Terminabweichungen bleiben fuer die spaetere Regeldatenbank.
