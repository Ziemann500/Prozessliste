# BPMN-Optikpruefung EK-005

Status: bestanden
Score: 9.6/10
Qualitaets-Gate: erreicht
Datum: 2026-06-15

## Gepruefte Dateien
- Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn`
- PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout-95.pdf`
- SVG-Vorschau: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.svg`
- Statischer Bericht: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.visual.md`

## Anlass
EK-005 wurde fachlich aktualisiert: Der Prozess startet mit der Pruefung des
Feldes `Menge in Anfrage` im Bestellvorschlag und dem Drilldown auf offene
Anfragen je Lieferant. Die alte Zeichnung war dadurch fachlich ueberholt.

## Pruefschritte
- BPMN-MD validiert.
- Modell-XML neu erzeugt und gegen Projektregeln validiert.
- Layout-XML neu erzeugt und gegen Projektregeln validiert.
- BPMN-DI mit `$bpmn-optik-pruefer` statisch geprueft.
- SVG- und PDF-Zeichnung neu erzeugt.
- BPMN-Toolimport mit `bpmn-moddle` bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Beschreibungs-PDF neu erzeugt.

## Wichtigste Feststellungen
- Der neue Drilldown-Einstieg ist sichtbar modelliert.
- Die Entscheidung `Fehlen relevante Angebote?` fuehrt entweder in die weitere
  Angebotsauswertung oder zur Entscheidung `Auf fehlende Angebote warten?`.
- Warten und Anmahnen sind als getrennte Endzustaende sichtbar.
- Pfeilanschluesse treffen den sichtbaren Symbolrand.
- Keine Fehler in der statischen DI-Pruefung.

## Resthinweise
- Warnung `large_canvas` bleibt bestehen. Die Zeichnung ist breit, aber nach
  aktueller Pruefung lesbar und erreicht das 9,5-Gate.
- Fachliche Detailkriterien fuer Warten vs. Anmahnen gehoeren spaeter in die
  Regeldatenbank.
