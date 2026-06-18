# Trigger/Input/Output-Ergaenzung

Stand: 2026-06-16

## Befund

Die Prozessdefinitionen enthielten Trigger, Input und Output bereits als
fachliche Informationen. In den daraus erzeugten Beschreibungs-PDFs waren
diese Informationen aber nicht als eigener Pflichtblock sichtbar. In den
Zeichnungs-PDFs waren Start und Ende teilweise erkennbar, `Input` und `Output`
aber nicht explizit als Prozessrahmen ausgewiesen.

## Umsetzung

- `scripts/generate_bpmn_description_pdf.py` erzeugt jetzt den Abschnitt
  `Prozessrahmen: Trigger, Input und Output`.
- `scripts/render_bpmn_xml_to_pdf.py` kann jetzt mit `--process-md` arbeiten
  und schreibt `Trigger`, `Input` und `Output` in den Kopf der Zeichnungs-PDFs.
- 15 Zeichnungs-PDFs wurden neu erzeugt.
- 15 Beschreibungs-PDFs wurden neu erzeugt.
- Das ZIP-Paket wurde neu erstellt:
  `output/pdf/prozesspakete_15_zeichnungen_und_beschreibungen.zip`

## Pruefung

- ZIP-Inhalt: 30 Dateien.
- 15 Zeichnungs-PDFs.
- 15 Beschreibungs-PDFs.
- Keine alten `lesbar`- oder `aus-xml`-Arbeitsstaende im ZIP.
- In allen 30 PDFs im ZIP sind `Trigger`, `Input` und `Output` vorhanden.
- Sichtpruefung der Zeichnungen per Kontaktbogen:
  `reports/bpmn-optik/zeichnungen-einkauf-trigger-input-output-2026-06-16-contactsheet.png`

## Ergebnis

Der Prozessrahmen ist jetzt in Zeichnung und Beschreibung sichtbar. Die
fachliche BPMN-Logik wurde dabei nicht veraendert.
