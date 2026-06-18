# BPMN-Optikpruefung

Status: bestanden
Score: 9.6/10
Qualitaets-Gate 9,5/10: erreicht

## 1. Gepruefte Dateien

- BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-004-anfragen-erstellen-und-versenden-layout.bpmn`
- SVG-Vorschau: `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.gate95.svg`
- PDF-Rendering: `prozessinventur/bpmn/zeichnungen/einkauf/EK-004-anfragen-erstellen-und-versenden-layout-95.pdf`
- Pruefbericht JSON: `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.gate95.visual.json`
- Pruefbericht Markdown: `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.gate95.visual.md`

## 2. Pruefmethode

- Statische DI-Pruefung: ja
- Visuelle Bildgrundlage: SVG-Vorschau und PDF-Rendering aus aktueller Layout-XML
- Rendering-Werkzeug: `bpmn_di_to_svg.py` und `render_bpmn_xml_to_pdf.py`
- Anzahl Verbesserungszyklen: 2

## 3. Bewertung

| Kriterium | Bewertung | Kommentar |
|---|---:|---|
| Textlesbarkeit | 9.7/10 | Keine abgeschnittenen Texte; separate Label-Bounds fuer Ereignisse und Gateways. |
| Ueberlappungen und Abstaende | 9.8/10 | Keine Ueberlappungen oder harten Abstandskonflikte. |
| Flussrichtung | 9.5/10 | Hauptfluss links nach rechts; Fehlerpfade klar in eigene Lanes gefuehrt. |
| Linienfuehrung | 9.6/10 | Keine Pfeilanschlussfehler, keine Symbolrand-Luecken, keine Linien durch Shapes. |
| Lanes/Pools | 9.7/10 | Einkauf, Systemroutine und ERP-Verantwortlicher getrennt und lesbar. |
| Diagrammgroesse/Dichte | 9.1/10 | Einzige Warnung: grosses Diagramm (`large_canvas`). |
| BPMN-Konventionsnaehe | 9.6/10 | Ereignisse, Gateways und Tasks bleiben symbolgerecht. |

## 4. Gefundene Probleme

- Erstpruefung: Score 5.2/10 wegen zu knapper Labels, Rueckspruengen und Kanten durch Shapes.
- Zwischenpruefung: Score 0.0/10, weil das historische EK-004-Layout nicht zur neuen Prozessstruktur passte.
- Abschlusspruefung: nur Warnung `large_canvas`.

## 5. Durchgefuehrte Verbesserungen

- EK-004-Layout-Skript auf die aktuelle Prozessstruktur angepasst.
- Drei Lanes gesetzt: Einkaeufer, Systemroutine, ERP-Verantwortlicher.
- Historische Rahmen-Gateway-Positionierung entfernt.
- Manuelle Einzelanfrage, Mailadressfehler und ERP-Fehlerpfad optisch getrennt.
- Label-Bounds fuer Ereignisse und Gateways gesetzt.
- Pfeilanschluesse auf sichtbare Symbolraender neu berechnet.

## 6. Restprobleme und Risiken

- Resthinweis `large_canvas`: Diagramm ist breit, aber lesbar und unterhalb des Sperrkriteriums.
- Externer BPMN-Werkzeugimport bzw. offizielle XSD-Pruefung steht noch aus.

## 7. Entscheidung

Die Layout-XML erreicht mit 9.6/10 das Qualitaets-Gate von 9,5/10. Es gibt keine aktiven harten Sperrkriterien. Die optische Pruefung nach `$bpmn-optik-pruefer` ist bestanden.
