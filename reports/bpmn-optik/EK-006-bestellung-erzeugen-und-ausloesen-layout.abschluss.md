# BPMN-Optikpruefung

Status: bestanden
Score: 9.6/10
Qualitaets-Gate 9,5/10: erreicht

## 1. Gepruefte Dateien

- BPMN-Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.bpmn`
- BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn`
- SVG-Vorschau: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.svg`
- PDF-Ansicht: `prozessinventur/bpmn/zeichnungen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-layout-95.pdf`
- Pruefbericht JSON: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.visual.json`
- Pruefbericht Markdown: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.visual.md`

## 2. Pruefmethode

- Statische DI-Pruefung: ja
- Visuelle Bildgrundlage: ja, SVG-Vorschau und PDF-Rendering erzeugt
- PDF-/Ausgabeseitenpruefung: ja, PDF aus Layout-XML erzeugt
- Rendering-Werkzeug: `scripts/render_bpmn_xml_to_pdf.py`
- Optikpruefung: `$bpmn-optik-pruefer`
- Anzahl Verbesserungszyklen: 3
- BPMN-Toolimport: `bpmn-moddle`, 0 Warnungen, Layout-XML mit 1 Prozess und 1 Diagramm

## 3. Bewertung

| Kriterium | Bewertung | Kommentar |
|---|---:|---|
| Textlesbarkeit | 9.7/10 | Aktivitaeten und Gateway-Labels sind lesbar. |
| Ueberlappungen und Abstaende | 9.8/10 | Keine Shape-Ueberlappungen, ausreichende Abstaende. |
| Flussrichtung | 9.6/10 | Hauptfluss links nach rechts; GL-Freigabe als separater Pfad. |
| Linienfuehrung | 9.6/10 | Pfeile treffen Symbolraender; keine Fehler oder Kreuzungswarnungen mehr. |
| Lanes/Pools | 9.5/10 | Rollenwechsel zu Einkaufsleiter, Geschaeftsleitung und Systemroutine sichtbar. |
| Diagrammgroesse/Dichte | 9.2/10 | Warnung `large_canvas`; Darstellung ist breit, aber noch lesbar. |
| PDF-/Ausgabeseitenwirkung | 9.5/10 | PDF wurde aus Layout-XML erzeugt und ist zentriert nutzbar. |
| BPMN-Konventionsnaehe | 9.8/10 | Ereignisse, Gateways und Aufgaben sind symbolgerecht angeordnet. |

## 4. Gefundene Probleme

- Erster Lauf: Pfeile f4 und f5 starteten nicht sauber am sichtbaren Gateway-Rand.
- Erster Lauf: f18 lief durch das Warte-Endereignis.
- Zweiter Lauf: f4 lag noch leicht neben dem sichtbaren Gateway-Rand.
- Finaler Lauf: nur noch Warnung `large_canvas`.

## 5. Durchgefuehrte Verbesserungen

- EK-006 in `scripts/optimize_bpmn_layout_xml_95.py` als kuratierte Layout-Konfiguration ergaenzt.
- Rollen-Lanes fuer Einkaeufer, Einkaufsleiter/Geschaeftsleitung und Systemroutine positioniert.
- GL-Freigabepfad separat unterhalb des Hauptflusses angeordnet.
- Kanten f4, f5 und f18 gezielt korrigiert, damit Pfeile Symbolraender treffen und nicht durch Ereignisse laufen.
- PDF und SVG nach jeder relevanten Korrektur neu erzeugt.

## 6. Restprobleme und Risiken

- Warnung `large_canvas`: Diagramm ist mit 3024 x 570 px breit.
- Fachliche Validierung mit konkretem Bestellbeispiel steht noch aus.
- Detailregeln werden nach Erstellung aller vorgesehenen Zeichnungen in der Regeldatenbank ausgearbeitet.

## 7. Entscheidung

Die EK-006-Layout-XML erreicht 9.6/10 und damit das 9,5-Gate.
Es gibt keine harten Sperrkriterien. Die Zeichnung ist technisch und optisch
fuer den aktuellen Arbeitsstand freigegeben; die fachliche Beispielvalidierung
bleibt als separater Restpunkt dokumentiert.
