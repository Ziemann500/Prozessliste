# Intensive PDF-Optikpruefung

Datei: `prozessinventur/bpmn/zeichnungen/projekt/PRJ-001-projektablauf-bpmn-layout-95.pdf`

Verwendete Grundlage:
- vorhandener Abschlussbericht: `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout.abschluss.md`
- erneute statische DI-Pruefung: `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout.recheck.visual.md`
- A3-nahe PNG-Vorschau aus denselben BPMN-DI-Koordinaten:
  `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout-95.a3-preview.png`

## Ergebnis

Die BPMN-DI-Geometrie ist technisch sauber: keine Ueberlappungen, keine
gemeldeten Pfeilanschlussfehler, keine gemeldeten Linien durch Shapes.

Die PDF-Seitenwirkung ist aber deutlich schwaecher als der statische Score
vermuten laesst.

## Was nicht gut ist

1. Die Zeichnung liegt als sehr schmaler Streifen am unteren Seitenrand.
   Der obere Seitenbereich bleibt fast vollstaendig leer.

2. Die Diagrammflaeche ist extrem breit im Verhaeltnis zur Hoehe. Dadurch
   wirkt das PDF wie eine lange Prozessleiste statt wie eine ausgewogene
   Prozesszeichnung.

3. In der Gesamtseitenansicht sind die Inhalte nur mit Zoom angenehm lesbar.
   Fuer Workshop, Ausdruck oder schnelle Durchsicht ist das unguenstig.

4. Mehrere Sequenzfluesse laufen sehr nah an Lane-Grenzen. Dadurch konkurrieren
   Prozesskante und Lane-Trennlinie visuell miteinander.

5. Der rechte Bereich ist unruhiger als der Rest: Der lange diagonale
   `nein`-Pfad und der steile Pfeil auf `PDF und Berichte erzeugen` sind
   technisch korrekt, aber optisch nicht elegant.

6. Der Nachklaerungspfad aus `Muss-Fragen klaeren` fuehrt als lange Diagonale
   zurueck in den Hauptfluss. Das ist nachvollziehbar, wirkt aber weniger
   ruhig als eine orthogonale Rueckfuehrung.

7. Die Lane `BPMN-Optikpruefung` enthaelt nur wenige Elemente, nimmt aber
   in der Gesamtstruktur viel Hoehe ein. Gleichzeitig wird die Gesamthoehe
   auf der PDF-Seite nicht sinnvoll genutzt.

## Bewertung

Der bestehende statische BPMN-Optikscore von 9.6/10 ist fuer die reine
DI-Geometrie plausibel.

Fuer die konkrete PDF-Seitenwirkung wuerde ich die Darstellung niedriger
bewerten. Hauptgrund ist nicht ein BPMN-Fehler, sondern die schlechte
Seitennutzung durch die extreme Breite und die Platzierung am unteren Rand.

## Empfehlung

Fuer eine wirklich gute PDF sollte das Layout nicht nur in der DI-Geometrie,
sondern auch im Seitenformat optimiert werden:

- Diagramm vertikal zentrieren.
- Die Prozesskette in zwei horizontale Abschnitte oder in eine kompaktere
  U-Form aufteilen.
- Lange Diagonalen durch orthogonale Kanten ersetzen.
- Kanten von Lane-Grenzen wegziehen.
- Den rechten Optikpruefungsbereich etwas entzerren.
- Alternativ zwei Darstellungen pflegen:
  1. BPMN-Detaildiagramm fuer Prozessdokumentation.
  2. Kompaktes Phasenbild fuer Projektkommunikation.

## Nacharbeit am 2026-06-14

Umgesetzt:

- Layout von einer langen Prozessleiste auf eine kompaktere Zwei-Zeilen-Struktur umgestellt.
- Diagrammbreite in der statischen Pruefung von ca. 5614 px auf ca. 3494 px reduziert.
- PDF-Renderer so angepasst, dass die Zeichnung im nutzbaren Seitenbereich zentriert wird.
- Linker Einstieg und rechter Optikbereich entzerrt.
- PDF, SVG und A3-Pruefvorschau neu erzeugt.

Neue Pruefung:

- Status: bestanden
- Score: 9.6/10
- Qualitaets-Gate 9,5/10: erreicht
- Restwarnung: `large_canvas`

Aktuelle Bewertung:

Die urspruengliche Hauptkritik, dass die Zeichnung als sehr schmaler Streifen
unten auf der PDF-Seite liegt, ist deutlich verbessert. Das Diagramm bleibt
breit, ist aber in der aktuellen PDF wesentlich ausgewogener und besser
lesbar.
