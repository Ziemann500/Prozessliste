# Scorecard fuer BPMN-Optikpruefung

Diese Scorecard bewertet die visuelle Qualitaet eines BPMN-Diagramms auf einer Skala von 0 bis 10. Ein Diagramm ist erst ab 9,5 freigegeben, wenn zusaetzlich keine harten Sperrkriterien aktiv sind.

## 1. Textlesbarkeit - 25 %

Bewerte:

- Alle Aktivitaetsnamen sind vollstaendig sichtbar.
- Texte sind nicht abgeschnitten.
- Schriftgroesse ist fuer Workshop- und Dokumentationszwecke ausreichend.
- Zeilenumbrueche sind sinnvoll.
- Lange Namen ueberfrachten das Diagramm nicht.
- Gateway-Ausgaenge sind verstaendlich beschriftet.

Punktabzug:

- -0,3 je leicht zu langem Label
- -0,5 je schwer lesbarem Label
- -1,0 je abgeschnittenem oder unlesbarem Label
- harter Cap: bei abgeschnittenem Text maximal 7,9 Gesamtpunktzahl

## 2. Ueberlappungen und Abstaende - 20 %

Bewerte:

- Keine Shapes ueberlappen sich.
- Zwischen Aufgaben, Gateways und Ereignissen ist genuegend Abstand.
- Parallelpfade sind klar getrennt.
- Lanes sind nicht gequetscht.

Richtwerte:

- Mindestabstand zwischen BPMN-Elementen: 40 px
- besserer Zielabstand: 60 bis 80 px
- Abstand paralleler Pfade: mindestens 80 px

Punktabzug:

- -1,0 je relevanter Ueberlappung
- -0,3 je zu engem Abstand
- harter Cap: bei relevanter Ueberlappung maximal 7,5 Gesamtpunktzahl

## 3. Flussrichtung und Prozessverstaendlichkeit - 15 %

Bewerte:

- Hauptfluss verlaeuft ueberwiegend von links nach rechts.
- Start und Ende sind klar erkennbar.
- Rueckspruenge sind selten und visuell eindeutig.
- Entscheidungslogik ist im Bild nachvollziehbar.

Punktabzug:

- -0,5 bei uneinheitlicher Leserichtung
- -0,7 bei schwer auffindbarem Start oder Ende
- -1,0 bei nicht nachvollziehbarem Hauptfluss
- harter Cap: bei unklarem Hauptfluss maximal 7,9 Gesamtpunktzahl

## 4. Linienfuehrung, Kreuzungen und Pfeilanschluesse - 15 %

Bewerte:

- Sequenzfluesse sind klar erkennbar.
- Linien kreuzen sich moeglichst selten.
- Linien laufen nicht durch Aufgaben, Gateways oder Ereignisse.
- Pfeilanfang und Pfeilende treffen den sichtbaren Symbolrand, besonders bei Ereigniskreisen und Gateways.
- Zwischen Pfeilspitze und Ereigniskreis bleibt kein sichtbarer Spalt.
- Schleifen sind sichtbar und nicht mit Hauptpfaden verwechselbar.
- Kanten verlaufen moeglichst orthogonal oder geordnet.

Punktabzug:

- -0,2 je vermeidbarer Kreuzung
- -0,4 je Linie, die durch ein fremdes Element laeuft
- -0,7 je Pfeilende, das sichtbar neben dem Ziel- oder Quellsymbol landet
- -0,7 je sichtbarem Spalt zwischen Pfeilspitze und Ereigniskreis
- -0,5 je unklarer Schleife
- harter Cap: bei sehr vielen Kreuzungen maximal 7,9 Gesamtpunktzahl
- harter Cap: wenn Pfeile sichtbare Symbolraender verfehlen, maximal 7,9 Gesamtpunktzahl

## 5. Lanes, Pools und Rollenverstaendlichkeit - 10 %

Bewerte:

- Lanes sind eindeutig beschriftet.
- Aktivitaeten liegen in der passenden Lane.
- Lane-Wechsel sind nachvollziehbar.
- Pool- und Lane-Groessen passen zum Inhalt.
- Rollenwechsel sind nicht optisch chaotisch.
- Sichtbare Lanes enthalten sichtbare fachliche Hauptelemente oder sind klar begruendet.
- Technische System-Lanes verdecken keine Handlung, die fachlich durch eine Rolle initiiert wird.

Punktabzug:

- -0,3 je unklarer Lane-Zuordnung
- -0,4 bei zu schmaler oder zu niedriger Lane
- -0,5 bei schwer verstaendlichem Rollenwechsel
- -0,8 bei leerer oder irrefuehrender Lane

## 6. Diagrammgroesse und Dichte - 10 %

Bewerte:

- Das Diagramm ist auf einer normalen Seite oder Workshop-Folie lesbar.
- Es sind nicht zu viele Elemente in einem Diagramm.
- Teilprozesse werden vorgeschlagen, wenn das Diagramm zu gross wird.
- White Space ist sinnvoll genutzt.
- Bei PDF/PNG/SVG-Ausgaben ist die Zeichnung auf der Seite sinnvoll zentriert.
- Die Ausgabe nutzt die Seite ausgewogen und liegt nicht als schmaler Streifen am Rand.
- Das Breite-Hoehe-Verhaeltnis passt zur Nutzung als Prozesszeichnung, nicht nur als lange Prozessleiste.

Richtwerte:

- Bis 25 BPMN-Elemente: meist gut beherrschbar
- 26 bis 40 BPMN-Elemente: erhoehte Layoutanforderung
- Ueber 40 BPMN-Elemente: Teilprozessbildung pruefen
- Sehr breite Diagramme zuerst kompakter anordnen: zweite Zeile, U-Form oder Teilprozess.

Punktabzug:

- -0,4 bei hoher Dichte
- -0,6 bei sehr grosser Breite/Hoehe ohne klare Struktur
- -1,0 wenn das Diagramm nur mit starkem Zoom verstaendlich ist
- -0,5 wenn viel ungenutzte Seitenflaeche entsteht, obwohl das Diagramm klein am Rand liegt
- -0,7 wenn die Zeichnung als schmaler Streifen am Seitenrand wirkt
- -0,5 wenn ein extremes Breite-Hoehe-Verhaeltnis die PDF-/Bildnutzung deutlich verschlechtert

## 7. BPMN-Konventionsnaehe im Layout - 5 %

Bewerte:

- Ereignisse, Aktivitaeten und Gateways sind visuell unterscheidbar.
- Ereignisse sind kreisfoermig und Gateways rautenfoermig; lange Labels werden separat positioniert.
- Gateways stehen an plausiblen Verzweigungs- und Zusammenfuehrungspunkten.
- Endereignisse sind klar sichtbar.
- Visuelle Darstellung unterstuetzt die BPMN-Logik.

Punktabzug:

- -0,2 je kleiner Konventionsabweichung
- -0,5 bei optisch verwirrender Gateway-Platzierung

## Harte Sperrkriterien

Diese Caps ueberschreiben die rechnerische Gesamtbewertung:

| Problem | Maximaler Score |
|---|---:|
| Keine bewertbaren Layoutinformationen | 6,0 |
| Kein Bild und keine DI-Geometrie | 6,0 |
| Relevante Ueberlappung | 7,5 |
| Abgeschnittener/unlesbarer Text | 7,9 |
| Hauptfluss nicht nachvollziehbar | 7,9 |
| Start oder Ende optisch nicht sichtbar | 7,5 |
| Sehr viele Linienkreuzungen | 7,9 |
| Pfeile verfehlen sichtbare Symbolraender | 7,9 |
| Sichtbarer Spalt zwischen Pfeil und Ereigniskreis | 7,9 |
| Diagramm nur mit starkem Zoom lesbar | 7,9 |
| Schmaler Diagrammstreifen am Seitenrand / schlechte Seitennutzung | 8,9 |
| Extremes Breite-Hoehe-Verhaeltnis ohne kompakte Struktur | 9,2 |
| Leere oder irrefuehrende Lane ohne fachliche Funktion | 9,2 |
| Fachliche Prozesslogik fuer Layout geaendert | nicht bestanden |

## Ergebnislogik

- Score >= 9,5 und keine Sperrkriterien: bestanden
- Score < 9,5: nicht bestanden, Verbesserungszyklus erforderlich
- Sperrkriterium aktiv: nicht bestanden oder Cap anwenden
- Nicht bewertbar: nicht bestanden, zuerst Layoutgrundlage herstellen
