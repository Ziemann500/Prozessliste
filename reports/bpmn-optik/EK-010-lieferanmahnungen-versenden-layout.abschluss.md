# BPMN-Optikpruefung

Status: bestanden
Score: 9.6/10
Qualitaets-Gate: erreicht

## Gepruefte Dateien
- BPMN-Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-010-lieferanmahnungen-versenden.bpmn`
- BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-010-lieferanmahnungen-versenden-layout.bpmn`
- SVG-Vorschau: `reports/bpmn-optik/EK-010-lieferanmahnungen-versenden-layout-preview.svg`
- PNG-Vorschau: `reports/bpmn-optik/EK-010-lieferanmahnungen-versenden-layout-preview-full.png`
- PDF-Ansicht: `prozessinventur/bpmn/zeichnungen/einkauf/EK-010-lieferanmahnungen-versenden-layout-95.pdf`
- Pruefbericht Markdown: `reports/bpmn-optik/EK-010-lieferanmahnungen-versenden-layout.visual.md`

## Wichtigste Feststellungen
- Die Zeichnung zeigt nach der EK-012-Uebergabe eine separate Lane `Verantwortlicher Einkaeufer`.
- Der Schritt `Massnahme entscheiden` ist sichtbar als Folge der Uebergabe an den Fehlteileprozess modelliert.
- Die vier bestaetigten Massnahmeoptionen sind als eigene Ausgaenge dargestellt: Storno/Neubestellung, Zusatzbestellung Fehlmenge, Fertigungsauftrag verschieben, Verkaufsauftrag verschieben.
- Alle vier Massnahmezweige laufen sichtbar in den gemeinsamen Schritt `Fehlteilemanagement aktualisieren`.
- Das Endereignis `Fehlteilemanagement aktualisiert` macht die unmittelbare Rueckwirkung auf Versorgungslage, Prioritaet oder Terminlage sichtbar.
- Es bestehen keine harten Sperrkriterien.

## Durchgefuehrte Verbesserungen
- EK-010 um den Schritt `Massnahme entscheiden` nach Uebergabe an den Fehlteileprozess und vier Massnahmeausgaenge erweitert.
- EK-010 um den gemeinsamen Rueckwirkungsschritt `Fehlteilemanagement aktualisieren` nach den vier Massnahmezweigen erweitert.
- Layout auf zwei Lanes erweitert und neu gerendert.
- Modell-XML und Layout-XML erneut technisch validiert.

## Resthinweise
- Der statische Check meldet nur `large_canvas`, weil die vier Massnahmezweige und deren Rueckwirkung auf das Fehlteilemanagement sichtbar dargestellt werden.
- Keine harten Sperrkriterien; Score bleibt bei 9.6/10.
