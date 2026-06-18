# Zeichnungsstand Einkauf - neutralisierte PDF-Hinweise

Stand: 2026-06-16

## Anlass

Die Zeichnungs-PDFs enthielten noch alte Statushinweise wie
`vorlaeufiger BPMN-Arbeitsstand` und `Fachliche Diagrammpruefung steht noch
aus`. Diese Hinweise passten nicht mehr zur neuen Statuslogik der
Prozesspakete.

## Umsetzung

- Renderer angepasst: `scripts/render_bpmn_xml_to_pdf.py`
- 15 aktuelle Zeichnungs-PDFs unter
  `prozessinventur/bpmn/zeichnungen/einkauf/*layout-95.pdf` neu erzeugt.
- 15 Beschreibungs-PDFs unter
  `prozessinventur/bpmn/beschreibungen/einkauf/*-beschreibung.pdf` neu
  erzeugt, damit die eingebetteten Zeichnungen ebenfalls aktuell sind.
- ZIP-Paket aktualisiert:
  `output/pdf/prozesspakete_15_zeichnungen_und_beschreibungen.zip`

## Pruefung

- Alle 15 Zeichnungs-PDFs haben genau eine Seite.
- Die alten Statushinweise sind in den Zeichnungs-PDFs nicht mehr enthalten.
- Sichtpruefung per Kontaktbogen:
  `reports/bpmn-optik/zeichnungen-einkauf-neutral-2026-06-16-contactsheet.png`
- Die fachliche BPMN-Geometrie wurde nicht veraendert; geaendert wurden nur
  neutrale Kopf- und Fussinformationen des PDF-Renderings.

## Ergebnis

Die Zeichnungen sind als aktuelle, neutrale BPMN-Zeichnungen im Paket
enthalten. Der Reifestatus bleibt getrennt im Statusbericht und in den
Beschreibungs-PDFs dokumentiert.
