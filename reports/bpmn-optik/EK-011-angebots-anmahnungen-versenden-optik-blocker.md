# EK-011 Angebots-Anmahnungen versenden - Optikpruefung

## Stand
- Datum: 2026-06-16
- Ergebnis: Blockiert
- Grund: Der nach Projektregel verpflichtende Skill `$bpmn-optik-pruefer` ist in der aktuellen Arbeitsumgebung nicht vorhanden.

## Erzeugte Artefakte
- Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-011-angebots-anmahnungen-versenden.bpmn`
- Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-011-angebots-anmahnungen-versenden-layout.bpmn`
- Zeichnungs-PDF: `prozessinventur/bpmn/zeichnungen/einkauf/EK-011-angebots-anmahnungen-versenden-layout-95.pdf`
- Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-011-angebots-anmahnungen-versenden-beschreibung.pdf`

## Technische Pruefung
- BPMN-MD-Notation validiert.
- Modell-XML mit `scripts/validate_bpmn_xml.py` validiert.
- Layout-XML mit `scripts/validate_bpmn_xml.py` validiert.
- PDF wurde gerendert und als PNG kontrolliert.

## Sichtpruefung ohne Freigabewertung
- Der Ablauf ist lesbar.
- Die Lanes `Einkauf` und `Navision / Anfrage-Routine` sind sichtbar.
- Die drei Endpfade `Angebot eingetragen`, `Teil bestellt` und `Lieferantensperre an EK-022 uebergeben` sind sichtbar getrennt.
- Diese Sichtpruefung ersetzt keine formale Bewertung nach `$bpmn-optik-pruefer`.

## Freigabestatus
- Keine optische Freigabe.
- Keine 9,5/10-Bewertung vergeben.
- Nachinstallation oder Bereitstellung des `$bpmn-optik-pruefer` erforderlich.
