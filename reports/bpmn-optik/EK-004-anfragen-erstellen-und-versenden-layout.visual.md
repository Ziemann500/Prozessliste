# BPMN-Optikprüfung – statische DI-Prüfung

Datei: `prozessinventur\bpmn\layout_xml\einkauf\EK-004-anfragen-erstellen-und-versenden-layout.bpmn`
Status: **nicht bestanden**
Score: **4.75/10**
Qualitäts-Gate 9.5/10: **nicht erreicht**

## Zusammenfassung

- BPMN-Elemente: 67
- Shapes: 16
- Hauptelemente: 14
- Kanten: 15
- Canvas: 1656.0 x 240.0 px
- Geschätzte Dichte: 0.238
- Fehler: 3
- Warnungen: 20

## Harte Caps

- Max. 7.9/10 wegen `label_may_not_fit`
- Max. 7.9/10 wegen `many_edge_crossings`

## Befunde

- **error / label_may_not_fit**: Beschriftung von start benötigt geschätzt 4 Zeilen, verfügbar sind ca. 2. (start)
- **warning / label_may_not_fit**: Beschriftung von gw1 benötigt geschätzt 3 Zeilen, verfügbar sind ca. 2. (gw1)
- **warning / label_may_not_fit**: Beschriftung von gw2 benötigt geschätzt 3 Zeilen, verfügbar sind ca. 2. (gw2)
- **error / label_may_not_fit**: Beschriftung von gw3 benötigt geschätzt 4 Zeilen, verfügbar sind ca. 2. (gw3)
- **warning / label_may_not_fit**: Beschriftung von end_ok benötigt geschätzt 3 Zeilen, verfügbar sind ca. 2. (end_ok)
- **error / label_may_not_fit**: Beschriftung von end_frame benötigt geschätzt 4 Zeilen, verfügbar sind ca. 2. (end_frame)
- **warning / backtracking_edge**: Kante f2 enthält einen deutlichen Rücksprung nach links. (f2)
- **warning / backtracking_edge**: Kante f7 enthält einen deutlichen Rücksprung nach links. (f7)
- **warning / backtracking_edge**: Kante f9 enthält einen deutlichen Rücksprung nach links. (f9)
- **warning / edge_crossing**: Sequenzflüsse f4 und f7 kreuzen sich wahrscheinlich. (f4, f7)
- **warning / edge_crossing**: Sequenzflüsse f4 und f9 kreuzen sich wahrscheinlich. (f4, f9)
- **warning / edge_crossing**: Sequenzflüsse f4 und f11 kreuzen sich wahrscheinlich. (f4, f11)
- **warning / edge_crossing**: Sequenzflüsse f4 und f12 kreuzen sich wahrscheinlich. (f4, f12)
- **warning / edge_crossing**: Sequenzflüsse f4 und f15 kreuzen sich wahrscheinlich. (f4, f15)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element t3. (f4, t3)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element gw2. (f4, gw2)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element t4. (f4, t4)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element t6. (f4, t6)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element t7. (f4, t7)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element t8. (f4, t8)
- **warning / edge_through_shape**: Kante f4 läuft wahrscheinlich durch Element end_ok. (f4, end_ok)
- **warning / edge_through_shape**: Kante f12 läuft wahrscheinlich durch Element t4. (f12, t4)
- **warning / edge_through_shape**: Kante f12 läuft wahrscheinlich durch Element t5. (f12, t5)
