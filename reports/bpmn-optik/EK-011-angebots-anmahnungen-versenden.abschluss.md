# BPMN-Optikpruefung

Status: bestanden
Score: 9,75/10
Qualitaets-Gate 9,5/10: erreicht

## 1. Gepruefte Dateien

- BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-011-angebots-anmahnungen-versenden-layout.bpmn`
- PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-011-angebots-anmahnungen-versenden-layout-95.pdf`
- SVG-Vorschau: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.preview.svg`
- Statischer Pruefbericht: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.visual.md`
- Pruefbericht JSON: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.visual.json`

## 2. Pruefmethode

- Statische DI-Pruefung: ja
- Visuelle Bildpruefung: ja, anhand gerenderter PDF-Seite
- PDF-/Ausgabeseitenpruefung: ja
- Rendering-Werkzeug: `scripts/render_bpmn_xml_to_pdf.py`
- Anzahl Verbesserungszyklen: 2

## 3. Bewertung

| Kriterium | Bewertung | Kommentar |
|---|---:|---|
| Textlesbarkeit | 9,7/10 | Texte sind sichtbar; Gateway- und Endevent-Labels sind lesbar. |
| Ueberlappungen und Abstaende | 9,8/10 | Keine Shape-Ueberlappungen, ausreichende Abstaende. |
| Flussrichtung | 9,6/10 | Hauptfluss ist von links nach rechts lesbar; Systempfad ist in eigener Lane sichtbar. |
| Linienfuehrung | 9,5/10 | Pfeile treffen die Symbolraender; ein leichter Ruecksprung bei f16 bleibt bewusst erhalten. |
| Lanes/Pools | 9,8/10 | Einkauf und Navision-Anfrage-Routine sind klar getrennt. |
| Diagrammgroesse/Dichte | 9,7/10 | Gegenueber dem alten Layout kompakter; kein extremes Breite-Hoehe-Verhaeltnis mehr. |
| PDF-/Ausgabeseitenwirkung | 9,5/10 | PDF ist lesbar und die Zeichnung ist nutzbar platziert. |
| BPMN-Konventionsnaehe | 9,8/10 | Ereignisse, Gateways und Tasks sind sauber unterscheidbar. |

## 4. Gefundene Probleme

- Altes Layout war zu breit: 3024 x 832 px, Verhaeltnis 3,6:1.
- Nach erster Kompaktierung trafen mehrere Kanten gw4 bzw. end_supplier_block noch nicht sauber.

## 5. Durchgefuehrte Verbesserungen

- EK-011-Layout in `scripts/optimize_bpmn_layout_xml_95.py` kompakter gesetzt.
- Lane-Breiten reduziert und System-Lane beibehalten.
- Waypoints fuer f16 bis f20 korrigiert, damit Pfeile sichtbare Symbolraender treffen.
- Layout-XML neu optimiert, validiert, als SVG und PDF neu gerendert.

## 6. Restprobleme und Risiken

- Kante f16 enthaelt einen leichten Ruecksprung nach links. Das ist wegen der Verbindung von Statusnachhaltung zum Gateway fachlich/visuell vertretbar und nicht sperrend.
- Fachliche Beispielvalidierung bleibt spaeter offen.

## 7. Entscheidung

Die BPMN-Zeichnung EK-011 erreicht mit 9,75/10 das Qualitaets-Gate von 9,5/10. Es bestehen keine harten Sperrkriterien. Die Zeichnung ist optisch freigegeben.
