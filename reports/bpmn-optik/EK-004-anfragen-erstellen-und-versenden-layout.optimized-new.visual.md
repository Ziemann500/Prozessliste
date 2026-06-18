# BPMN-Optikprüfung – statische DI-Prüfung

Datei: `prozessinventur\bpmn\layout_xml\einkauf\EK-004-anfragen-erstellen-und-versenden-layout.bpmn`
Status: **nicht bestanden**
Score: **0.0/10**
Qualitäts-Gate 9.5/10: **nicht erreicht**

## Zusammenfassung

- BPMN-Elemente: 87
- Shapes: 20
- Hauptelemente: 17
- Kanten: 21
- Canvas: 3764.0 x 540.0 px
- Geschätzte Dichte: 0.114
- Fehler: 16
- Warnungen: 16

## Harte Caps

- Max. 7.9/10 wegen `edge_endpoint_misses_symbol`

## Befunde

- **warning / label_may_not_fit**: Beschriftung von gw4 benötigt geschätzt 3 Zeilen, verfügbar sind ca. 2. (gw4)
- **warning / label_may_not_fit**: Beschriftung von end_no_request benötigt geschätzt 3 Zeilen, verfügbar sind ca. 2. (end_no_request)
- **error / edge_source_gap_to_symbol**: Kante f3 startet ca. 730 px ausserhalb des sichtbaren Gateway-Rands von gw1. (f3, gw1)
- **error / edge_source_misses_symbol**: Kante f3 startet ca. 730 px neben dem sichtbaren Symbolrand von gw1. (f3, gw1)
- **error / edge_source_gap_to_symbol**: Kante f11 startet ca. 1470 px ausserhalb des sichtbaren Symbolbereichs von t5. (f11, t5)
- **error / edge_source_misses_symbol**: Kante f11 startet ca. 1470 px neben dem sichtbaren Symbolrand von t5. (f11, t5)
- **error / edge_target_gap_to_symbol**: Kante f11b endet ca. 2120 px ausserhalb des sichtbaren Symbolbereichs von t6. (f11b, t6)
- **error / edge_target_misses_symbol**: Kante f11b endet ca. 2120 px neben dem sichtbaren Symbolrand von t6. (f11b, t6)
- **warning / backtracking_edge**: Kante f11b enthält einen deutlichen Rücksprung nach links. (f11b)
- **error / edge_target_gap_to_symbol**: Kante f13a endet ca. 2280 px ausserhalb des sichtbaren Symbolbereichs von t7. (f13a, t7)
- **error / edge_target_misses_symbol**: Kante f13a endet ca. 2280 px neben dem sichtbaren Symbolrand von t7. (f13a, t7)
- **warning / backtracking_edge**: Kante f13a enthält einen deutlichen Rücksprung nach links. (f13a)
- **error / edge_source_gap_to_symbol**: Kante f14a startet ca. 2150 px ausserhalb des sichtbaren Symbolbereichs von t7. (f14a, t7)
- **error / edge_source_misses_symbol**: Kante f14a startet ca. 2150 px neben dem sichtbaren Symbolrand von t7. (f14a, t7)
- **error / edge_source_gap_to_symbol**: Kante f14b startet ca. 2150 px ausserhalb des sichtbaren Symbolbereichs von t7. (f14b, t7)
- **error / edge_source_misses_symbol**: Kante f14b startet ca. 2150 px neben dem sichtbaren Symbolrand von t7. (f14b, t7)
- **warning / backtracking_edge**: Kante f14b enthält einen deutlichen Rücksprung nach links. (f14b)
- **error / edge_target_gap_to_symbol**: Kante f14c endet ca. 2280 px ausserhalb des sichtbaren Symbolbereichs von t7. (f14c, t7)
- **error / edge_target_misses_symbol**: Kante f14c endet ca. 2280 px neben dem sichtbaren Symbolrand von t7. (f14c, t7)
- **warning / backtracking_edge**: Kante f14c enthält einen deutlichen Rücksprung nach links. (f14c)
- **error / edge_target_gap_to_symbol**: Kante f14d endet ca. 2280 px ausserhalb des sichtbaren Symbolbereichs von t7. (f14d, t7)
- **error / edge_target_misses_symbol**: Kante f14d endet ca. 2280 px neben dem sichtbaren Symbolrand von t7. (f14d, t7)
- **warning / edge_crossing**: Sequenzflüsse f2 und f11b kreuzen sich wahrscheinlich. (f2, f11b)
- **warning / edge_crossing**: Sequenzflüsse f2 und f13a kreuzen sich wahrscheinlich. (f2, f13a)
- **warning / edge_crossing**: Sequenzflüsse f2 und f14a kreuzen sich wahrscheinlich. (f2, f14a)
- **warning / edge_crossing**: Sequenzflüsse f2 und f14c kreuzen sich wahrscheinlich. (f2, f14c)
- **warning / edge_through_shape**: Kante f3 läuft wahrscheinlich durch Element t1. (f3, t1)
- **warning / edge_through_shape**: Kante f3 läuft wahrscheinlich durch Element gw4. (f3, gw4)
- **warning / edge_through_shape**: Kante f3 läuft wahrscheinlich durch Element t6a. (f3, t6a)
- **warning / edge_through_shape**: Kante f3 läuft wahrscheinlich durch Element t7a. (f3, t7a)
- **warning / edge_through_shape**: Kante f14a läuft wahrscheinlich durch Element t6a. (f14a, t6a)
- **warning / large_canvas**: Diagramm ist sehr groß (3764x540 px).
