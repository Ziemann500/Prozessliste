# BPMN-Optikprüfung – statische DI-Prüfung

Datei: `prozessinventur\bpmn\layout_xml\einkauf\EK-001-bestellvorschlag-generieren-layout.bpmn`
Status: **nicht bestanden**
Score: **6.17/10**
Qualitäts-Gate 9.5/10: **nicht erreicht**

## Zusammenfassung

- BPMN-Elemente: 41
- Shapes: 10
- Hauptelemente: 9
- Kanten: 8
- Canvas: 1476.0 x 80.0 px
- Geschätzte Dichte: 0.494
- Fehler: 4
- Warnungen: 5

## Harte Caps

- Max. 7.9/10 wegen `label_may_not_fit`

## Befunde

- **error / label_may_not_fit**: Beschriftung von start benötigt geschätzt 5 Zeilen, verfügbar sind ca. 2. (start)
- **error / label_may_not_fit**: Beschriftung von gw1 benötigt geschätzt 6 Zeilen, verfügbar sind ca. 2. (gw1)
- **error / label_may_not_fit**: Beschriftung von end_ok benötigt geschätzt 4 Zeilen, verfügbar sind ca. 2. (end_ok)
- **error / label_may_not_fit**: Beschriftung von end_skip benötigt geschätzt 5 Zeilen, verfügbar sind ca. 2. (end_skip)
- **warning / edge_crossing**: Sequenzflüsse f5 und f8 kreuzen sich wahrscheinlich. (f5, f8)
- **warning / edge_through_shape**: Kante f5 läuft wahrscheinlich durch Element t4. (f5, t4)
- **warning / edge_through_shape**: Kante f5 läuft wahrscheinlich durch Element t5. (f5, t5)
- **warning / edge_through_shape**: Kante f5 läuft wahrscheinlich durch Element end_ok. (f5, end_ok)
- **warning / high_density**: Diagramm wirkt dicht: Shape-Fläche ca. 49% der nutzbaren Fläche.
