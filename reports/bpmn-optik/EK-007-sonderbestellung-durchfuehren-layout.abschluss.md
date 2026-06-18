# BPMN-Optikpruefung

Status: bestanden
Score: 9.75/10
Qualitaets-Gate 9,5/10: erreicht

## 1. Gepruefte Dateien

- BPMN-Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-007-sonderbestellung-durchfuehren.bpmn`
- BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-007-sonderbestellung-durchfuehren-layout.bpmn`
- SVG-Vorschau: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.svg`
- PDF-Ansicht: `prozessinventur/bpmn/zeichnungen/einkauf/EK-007-sonderbestellung-durchfuehren-layout-95.pdf`
- Pruefbericht JSON: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.visual.json`
- Pruefbericht Markdown: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.visual.md`

## 2. Pruefmethode

- Statische DI-Pruefung: ja
- Visuelle Bildgrundlage: ja, SVG-Vorschau und PDF-Rendering erzeugt
- PDF-/Ausgabeseitenpruefung: ja, PDF aus Layout-XML erzeugt und als PNG gerendert kontrolliert
- Rendering-Werkzeug: `scripts/render_bpmn_xml_to_pdf.py`
- Optikpruefung: `$bpmn-optik-pruefer`
- Anzahl Verbesserungszyklen: 4
- BPMN-Toolimport: `bpmn-moddle`, 0 Warnungen, Modell-XML mit 1 Prozess und 0 Diagrammen, Layout-XML mit 1 Prozess und 1 Diagramm

## 3. Bewertung

| Kriterium | Bewertung | Kommentar |
|---|---:|---|
| Textlesbarkeit | 9.8/10 | Aktivitaeten, Gateways und Ereignislabels sind im PDF deutlich besser lesbar als in der vorherigen breiten Fassung. |
| Ueberlappungen und Abstaende | 9.8/10 | Keine Shape-Ueberlappungen, ausreichend Abstaende. |
| Flussrichtung | 9.7/10 | Hauptfluss links nach rechts mit bewusstem mehrzeiligem Verlauf zur besseren Lesbarkeit. |
| Linienfuehrung | 9.5/10 | Pfeile treffen die Symbolraender; eine Rueckfuehrung bleibt als akzeptierte Warnung dokumentiert. |
| Lanes/Pools | 9.8/10 | Die ausfuehrende Einkaufsrolle ist eindeutig sichtbar; Antragsteller/Fachbereich bleibt als Rueckfrageempfaenger dokumentiert, aber nicht als eigene BPMN-Lane. |
| Diagrammgroesse/Dichte | 9.6/10 | Gegenueber der alten breiten Prozessleiste deutlich kompakter: Canvas 1964 x 720 px. |
| PDF-/Ausgabeseitenwirkung | 9.6/10 | PDF nutzt die Seite deutlich besser; der Prozess ist als mehrzeiliges Diagramm lesbar. |
| BPMN-Konventionsnaehe | 9.9/10 | Ereignisse, Gateways und Aufgaben sind symbolgerecht angeordnet. |

## 4. Gefundene Probleme

- Erste freigegebene Fassung war trotz statischem Score nicht gut lesbar, weil sie als breite Prozessleiste mit viel Weissraum erschien.
- Zwischenfassung: bessere Seitenwirkung, aber Ueberlappungen im Klaerbereich.
- Finaler kuratierter Layoutlauf nach Rollenkorrektur: keine Fehler, nur eine akzeptierte Warnung `backtracking_edge` fuer f10.

## 5. Durchgefuehrte Verbesserungen

- EK-007 in `scripts/optimize_bpmn_layout_xml_95.py` auf eine kompaktere mehrzeilige Anordnung umgestellt.
- Canvas von einer breiten Prozessleiste auf 1964 x 720 px gebracht.
- Systemroutine-Lane entfernt; der Schritt `Sonderbestellung senden` liegt fachlich in der Lane `Einkaeuferin Sonderbestellungen`.
- Antragsteller/Fachbereich als Rueckfrageempfaenger dokumentiert, aber aus der BPMN-Lane-Struktur entfernt.
- Klaerpfade fuer unvollstaendige Bedarfsmeldung und Lieferantenklaerung unterhalb des Hauptflusses positioniert.
- Kanten im Klaerbereich nachkorrigiert, damit keine Ueberlappungen oder Durchlaeufe durch Elemente bleiben.
- PDF-Zeichnung visuell als gerendertes PNG geprueft.
- Lokaler `$bpmn-optik-pruefer` wurde erweitert: breite, niedrige Prozessleisten werden kuenftig als `strip_like_canvas` bzw. `extreme_aspect_ratio` erkannt und koennen das Gate deckeln.

## 6. Restprobleme und Risiken

- Eine Warnung `backtracking_edge` fuer f10 bleibt, weil der Ja-Pfad aus dem Gateway zur kompakteren mehrzeiligen Darstellung nach unten gefuehrt wird.
- Fachliche Validierung mit konkretem Sonderbestellungsbeispiel steht noch aus.
- Versandweg der Sonderbestellung ist geklaert: Navision-Mailroutine oder Webbestellung. Vertiefungsrelevant bleibt nur, wann welche Variante genutzt wird.
- Lieferantenpfad ist geklaert: Wenn der Lieferant nicht vorhanden oder nicht verwendbar ist, wird der Lieferant angelegt und die Sonderbestellung danach fortgesetzt.
- Abbruchpfad ist geklaert: Wenn die CWA-Bedarfsmeldung unvollstaendig oder nicht bestellfaehig ist, wird der Vorgang abgebrochen und beendet; der Artikel muss neu beantragt werden.
- Detailregeln zur Bestellfaehigkeit und Lieferantenverwendbarkeit werden nach Erstellung aller vorgesehenen Zeichnungen in der Regeldatenbank ausgearbeitet.

## 7. Entscheidung

Die EK-007-Layout-XML erreicht nach Rollenkorrektur 9.75/10 und damit das 9,5-Gate.
Es gibt keine harten Sperrkriterien. Die vorherige breite Fassung wurde wegen
schlechter Lesbarkeit verworfen; die neue mehrzeilige Darstellung ohne
Systemroutine-Lane ist fuer den aktuellen Arbeitsstand technisch und optisch freigegeben. Fachliche
Beispielvalidierung und Detailregeldatenbank bleiben als separate Restpunkte
dokumentiert.
