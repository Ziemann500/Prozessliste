---
name: bpmn-optik-pruefer
description: Prüft und optimiert die visuelle Qualität von BPMN-Diagrammen aus BPMN-XML, SVG, PNG oder PDF inklusive DI-Geometrie, PDF-/Ausgabeseitenwirkung, Lesbarkeit, Überlappungen, Linienführung, Pfeilanschlüssen, Zentrierung und Qualitäts-Gate >= 9,5/10. Verwenden bei Optikprüfung, Layoutprüfung, PDF-Prüfung, schlechter Seitennutzung, abgeschnittenen Texten, Linienkreuzungen oder BPMN-Diagrammverbesserung.
---

# BPMN-Optik-Prüfer

## Zweck

Dieser Skill prüft und verbessert die optische Qualität von BPMN-Diagrammen. Er wird nach der fachlichen und technischen BPMN-XML-Prüfung eingesetzt. Ziel ist ein Diagramm, das für Workshops, Prozessdokumentation, ERP-Auswahl und ERP-Einführung gut lesbar ist.

Der Skill arbeitet mit einem verbindlichen Qualitäts-Gate:

- Ein Diagramm ist nur freigegeben, wenn die Optikbewertung mindestens 9,5 von 10 erreicht.
- Bei einer Bewertung unter 9,5 darf das Diagramm nicht als bestanden gemeldet werden.
- Bei einer Bewertung unter 9,5 muss zuerst ein Verbesserungsplan erstellt, umgesetzt und erneut geprüft werden.
- Wenn 9,5 trotz sinnvoller Verbesserungen nicht erreichbar ist, melde transparent „nicht bestanden“ und erkläre die Blocker.

Wichtig: Der Skill garantiert nicht mathematisch, dass jeder Mensch das Diagramm als 9,5/10 empfindet. Er erzwingt aber einen überprüfbaren Prüflauf mit Score, harten Sperrkriterien und Wiederholungen, bis das definierte Qualitäts-Gate erreicht oder ein Blocker dokumentiert ist.

## Eingaben

Akzeptiere eine oder mehrere dieser Eingaben:

- BPMN-XML-Datei, typischerweise `.bpmn` oder `.xml`
- gerendertes Diagramm als `.svg`, `.png` oder `.pdf`
- vorhandener Prüfbericht aus XML-Prüfer oder BPMN-Validator
- Rendering-Skript oder Projekt-Tooling, das aus BPMN-XML ein Bild erzeugt

Wenn nur BPMN-XML vorhanden ist, prüfe zuerst, ob BPMN-DI-Layoutinformationen enthalten sind. Wenn ja, nutze die DI-Koordinaten für die statische Prüfung und erzeuge zusätzlich eine einfache SVG-Vorschau mit `scripts/bpmn_di_to_svg.py`. Wenn ein projektinternes Rendering-Werkzeug vorhanden ist, verwende dieses bevorzugt für die echte Enddarstellung.

## Grundregeln

1. Verändere nicht die fachliche Prozesslogik, nur um das Layout schöner zu machen.
2. Erhalte vorhandene BPMN-IDs, soweit möglich.
3. Ändere Namen von Aktivitäten, Gateways oder Ereignissen nur, wenn der Nutzer dies erlaubt oder wenn eine alternative Kurzbezeichnung eindeutig als Layoutvorschlag dokumentiert wird.
4. Erzeuge keine „scheinbare“ Freigabe ohne Bild- oder Layoutgrundlage.
5. Wenn kein echtes Rendering möglich ist, unterscheide klar zwischen „statische DI-Prüfung“ und „visuelle Bildprüfung“.
6. Unter 9,5 ist der Status immer „nicht bestanden“.
7. Ein bestandenes Ergebnis muss sowohl einen Score als auch die wichtigsten Prüfargumente enthalten.
8. Bewerte nicht nur die BPMN-DI-Geometrie. Eine technisch saubere Zeichnung kann als PDF, PNG oder SVG-Ausgabe trotzdem schlecht nutzbar sein.
9. Wenn ein Ausgabeformat erzeugt wird, muss die Seitenwirkung separat geprüft und im Bericht dokumentiert werden.
10. Eine rein statische DI-Prüfung reicht nicht für eine Freigabe, wenn ein PDF, PNG oder SVG erzeugt wird. Die gerenderte Ausgabe muss sichtbar geprüft werden.
11. Leere, irreführende oder fachlich falsche Lanes sind Optik- und Verständlichkeitsprobleme. System-Lanes dürfen keine fachliche Rollenhandlung verdecken.

## Schrittweiser Prüflauf

### Schritt 1: Arbeitskontext erfassen

Finde die relevanten Dateien:

- BPMN-XML
- vorhandene SVG-/PNG-/PDF-Renderings
- Projektregeln für BPMN-Diagramme
- vorhandene Skripte zum Rendern, Validieren oder Layouten
- erwartetes Ausgabeformat

Dokumentiere im Prüfbericht:

- geprüfte Datei(en)
- verwendetes Rendering
- verwendete Prüfmethode
- ob die BPMN-XML bereits technisch geprüft wurde
- ob die Ausgabe als PDF/PNG/SVG auf der Seite bzw. Fläche sinnvoll nutzbar ist
- ob alle sichtbaren Lanes eine fachliche Funktion haben und sichtbare Aktivitäten enthalten

### Schritt 2: Layoutgrundlage herstellen

Nutze diese Reihenfolge:

1. Vorhandenes offizielles Rendering des Projekts verwenden.
2. Falls nicht vorhanden: vorhandenes Projekt-Rendering-Skript ausführen.
3. Falls nicht vorhanden: aus BPMN-DI mit `scripts/bpmn_di_to_svg.py` eine SVG-Vorschau erzeugen.
4. Falls keine BPMN-DI vorhanden ist: Layout als nicht bewertbar einstufen, Score maximal 6,0, und zunächst DI-Layout erzeugen lassen.
5. Wenn ein PDF oder seitenbezogenes Bild vorhanden ist: zusätzlich die konkrete Ausgabeseite prüfen, nicht nur die XML-Koordinaten.

Beispielbefehle:

```bash
python .agents/skills/bpmn-optik-pruefer/scripts/bpmn_di_to_svg.py input.bpmn --output reports/input.preview.svg
python .agents/skills/bpmn-optik-pruefer/scripts/bpmn_visual_static_check.py input.bpmn --output reports/input.visual.json --markdown reports/input.visual.md --min-score 9.5
```

### Schritt 3: Statische Geometrieprüfung

Führe bei BPMN-XML mit DI-Koordinaten die statische Prüfung aus. Prüfe mindestens:

- fehlende BPMN-DI-Informationen
- ungültige Bounds
- überlappende Elemente
- zu geringe Abstände
- zu kleine Elemente
- zu lange Beschriftungen im Verhältnis zur Elementgröße
- Linienkreuzungen
- Pfeilanfang und Pfeilende muessen den sichtbaren Rand von Ereignissen, Gateways und Aufgaben treffen; zwischen Pfeil und Kreis darf kein sichtbarer Spalt bleiben
- rückwärts laufende Sequenzflüsse
- Sequenzflüsse durch fremde Elemente
- zu hohe Diagrammdichte
- auffällige Canvas-Größe
- auffälliges Breite-Höhe-Verhältnis, z. B. lange Prozessleiste statt ausgewogener Zeichnung
- leere oder irreführende Lanes ohne sichtbare Hauptelemente

Die statische Prüfung ist kein Ersatz für die visuelle Prüfung, aber sie findet objektivierbare Layoutprobleme.

### Schritt 4: Visuelle Bildprüfung

Prüfe das gerenderte Bild Schritt für Schritt:

1. Gesamteindruck und Leserichtung
   - Verläuft der Hauptfluss klar von links nach rechts?
   - Ist Start links und Ende rechts oder unten logisch angeordnet?
   - Ist das Diagramm auf den ersten Blick verständlich?

2. Lesbarkeit der Texte
   - Sind alle Aktivitäten lesbar?
   - Sind Texte abgeschnitten?
   - Sind Zeilenumbrüche sinnvoll?
   - Sind Beschriftungen weder zu lang noch zu klein?

3. Elementabstände
   - Überlappen Elemente?
   - Sind Abstände zwischen Aufgaben, Gateways und Ereignissen ausreichend?
   - Wirkt das Diagramm gequetscht oder unausgewogen?

4. Linienführung
   - Kreuzen sich Linien unnötig?
   - Laufen Linien durch Aufgaben oder Gateways?
   - Treffen Pfeile den sichtbaren Rand des Ziel-/Quellsymbols, besonders bei Kreisen und Gateways?
   - Ist zwischen Pfeilspitze und Ereigniskreis kein sichtbarer Spalt?
   - Sind Rücksprünge und Schleifen klar erkennbar?
   - Sind Kanten möglichst orthogonal und nachvollziehbar?

5. Gateways und Entscheidungen
   - Stehen Gateways direkt vor oder nach der Entscheidung?
   - Sind ausgehende Pfade verständlich beschriftet?
   - Sind Ja/Nein- oder Alternativpfade optisch eindeutig?

6. Lanes und Pools
   - Sind Lanes breit und hoch genug?
   - Liegen Aktivitäten in der passenden Lane?
   - Sind Lane-Wechsel nachvollziehbar?
   - Wird die Zusammenarbeit zwischen Rollen deutlich?
   - Enthalten sichtbare Lanes auch sichtbare fachliche Aktivitäten?
   - Verdeckt eine System-Lane eine Handlung, die fachlich durch eine Rolle initiiert wird?

7. Diagrammgröße und Modularisierung
   - Ist das Diagramm auf einer normalen Seite lesbar?
   - Enthält es zu viele Elemente?
   - Sollte ein Abschnitt als Teilprozess ausgelagert werden?

8. Ausgabeseite und Seitenwirkung
   - Ist die Zeichnung im PDF/PNG/SVG sinnvoll zentriert?
   - Liegt das Diagramm als schmaler Streifen am oberen, unteren oder seitlichen Rand?
   - Bleibt unverhältnismäßig viel leere Fläche auf der Seite?
   - Ist das Breite-Höhe-Verhältnis für eine Workshop- oder Dokumentationsseite brauchbar?
   - Wird der Inhalt ohne starkes Zoomen oder horizontales Scrollen verständlich?
   - Wirkt die Zeichnung wie ein Prozessdiagramm und nicht nur wie eine lange Prozessleiste?

### Schritt 5: Bewertung nach Scorecard

Bewerte auf 10 Punkte. Nutze die Scorecard in `references/scorecard.md`.

Kurzgewichtung:

- Textlesbarkeit: 25 %
- Überlappungen und Abstände: 20 %
- Flussrichtung und Prozesslogik im Bild: 15 %
- Linienführung und Kreuzungen: 15 %
- Lanes, Pools und Rollenverständlichkeit: 10 %
- Diagrammgröße und Dichte: 10 %
- BPMN-Konventionsnähe im Layout: 5 %

Wenn ein PDF oder seitenbezogenes Rendering vorhanden ist, bewerte die
Ausgabeseitenwirkung innerhalb von Diagrammgröße/Dichte ausdrücklich mit.
Dokumentiere bei Bedarf getrennt:

- DI-Geometrie-Score
- PDF-/Ausgabeseiten-Score
- Gesamtentscheidung

### Schritt 6: Harte Sperrkriterien anwenden

Auch wenn die Summe rechnerisch höher wäre, gelten diese Maximalwerte:

- Fehlende oder nicht bewertbare Layoutinformationen: maximal 6,0
- Nicht gerendertes Bild und keine DI-Geometrie: maximal 6,0
- Eine oder mehrere relevante Elementüberlappungen: maximal 7,5
- Abgeschnittener oder offensichtlich unlesbarer Text: maximal 7,9
- Hauptfluss nicht nachvollziehbar: maximal 7,9
- Start oder Ende nicht sichtbar bzw. optisch verloren: maximal 7,5
- Sehr viele Linienkreuzungen: maximal 7,9
- Diagramm nur mit starkem Zoom lesbar: maximal 7,9
- Diagramm liegt als schmaler Streifen am Seitenrand oder nutzt die Seite offensichtlich schlecht: maximal 8,9
- Extremes Breite-Höhe-Verhältnis ohne kompakte Struktur: maximal 9,2
- Leere oder irreführende Lane ohne fachliche Funktion: maximal 9,2
- Fachliche Prozesslogik wurde für Layoutzwecke verändert: Status „nicht bestanden“, unabhängig vom Score

### Schritt 7: Verbesserungsplan erstellen

Wenn Score < 9,5 oder ein Sperrkriterium aktiv ist, erstelle einen konkreten Verbesserungsplan. Priorität:

1. Überlappungen beseitigen
2. abgeschnittene oder zu lange Texte lesbar machen
3. Hauptfluss von links nach rechts ordnen
4. Gateways und Alternativpfade klar platzieren
5. Linienkreuzungen reduzieren
6. Lanes vergrößern und Aktivitäten sauber ausrichten
7. Diagramm entzerren oder Teilprozesse vorschlagen
8. Ausgabeseite optimieren: zentrieren, besser skalieren, zweite Zeile/U-Form prüfen
9. leere oder irreführende Lanes entfernen oder fachlich richtig zuordnen
10. erst danach kosmetische Feinheiten

Der Verbesserungsplan muss konkrete Änderungen enthalten, z. B.:

- Task `Activity_123` von x=340/y=120 auf x=460/y=120 verschieben
- Shape-Breite von 100 auf 160 erhöhen
- Gateway zwischen Prüfung und Alternativpfaden zentrieren
- Edge-Waypoints orthogonal führen
- Pfeil-Waypoints auf den sichtbaren Rand von Kreis, Gateway oder Aufgabe setzen
- Lane-Höhe um 80 px erhöhen
- Label-Bounds vergrößern
- Diagramm im PDF vertikal und horizontal zentrieren
- Sehr breite Prozesskette in zwei horizontale Abschnitte oder eine U-Form umlegen
- Lange Diagonalen durch orthogonale Kanten ersetzen
- Sequenzflüsse von Lane-Grenzlinien abrücken
- Leere Lane entfernen oder die zugehörigen Aktivitäten fachlich korrekt dort platzieren

### Schritt 8: Layout verbessern

Verbessere bevorzugt die BPMN-DI-Informationen:

- `dc:Bounds` für Position und Größe von Shapes
- `di:waypoint` für Kantenverläufe
- `bpmndi:BPMNLabel` und Label-Bounds, falls vorhanden
- Lane- und Pool-Bounds

Wichtig fuer Ereignisse und Gateways:

- Ereignisse behalten quadratische Bounds, typischerweise 36 bis 44 px.
- Gateways behalten quadratische Bounds, typischerweise 50 bis 60 px.
- Lange Ereignis- oder Gateway-Namen werden ueber `bpmndi:BPMNLabel` mit eigenen Label-Bounds lesbar gemacht, nicht durch breite Kreis- oder Gateway-Bounds.
- Sequenzfluss-Waypoints muessen am sichtbaren Symbolrand beginnen bzw. enden. Bei Ereignissen ist das der Kreisrand, nicht der linke oder rechte Rand eines breiten Label-Bereichs.
- Fuer PDF-/Bilddarstellungen sollen Pfeilspitzen minimal in den Ereigniskreis hineinragen, damit durch Strichstaerke oder Antialiasing kein sichtbarer Spalt zwischen Kreis und Pfeil entsteht.

Nutze ein konsistentes Raster:

- horizontale Rasterung: 40 px
- vertikale Rasterung: 40 px
- Mindestabstand zwischen Aufgaben: 60 px
- Mindestabstand zwischen parallelen Pfaden: 80 px
- Standard-Taskbreite: 160 bis 220 px
- Standard-Taskhöhe: 80 bis 100 px
- Gatewaygröße: 50 bis 60 px
- Ereignisgröße: 36 bis 44 px

Wenn das Diagramm sehr breit und niedrig wird, prüfe vor der Freigabe eine
kompaktere Anordnung:

- Hauptfluss in zwei Zeilen mit klarer Leserichtung
- U-Form, wenn die fachliche Reihenfolge dadurch nicht unklar wird
- Teilprozessbildung, wenn zu viele Elemente oder Ausnahmen in einem Bild liegen
- separate Darstellungen, z. B. Detail-BPMN für Dokumentation und kompaktes Phasenbild für Kommunikation

Optimiere die Ausgabe selbst:

- PDF/PNG/SVG soll die Zeichnung im nutzbaren Bereich zentrieren.
- Es darf keine große ungenutzte Seitenfläche entstehen, während das Diagramm klein am Rand liegt.
- Linien sollen nicht direkt auf Lane-Grenzen entlanglaufen.
- Lange diagonale Kanten sind nur akzeptabel, wenn eine orthogonale Führung schlechter wäre.

Ändere die fachlichen Namen nicht automatisch. Wenn ein Name sehr lang ist, erhöhe zuerst die Breite oder Label-Bounds. Schlage zusätzlich eine Kurzbezeichnung vor, aber markiere sie als fachlich freizugeben.

### Schritt 9: Erneut rendern und erneut prüfen

Nach jeder Verbesserung:

1. BPMN-XML speichern
2. Bild neu rendern
3. statische Prüfung erneut ausführen
4. visuelle Prüfung erneut durchführen
5. Score neu berechnen

Wiederhole den Zyklus, bis:

- Score >= 9,5 erreicht ist und keine Sperrkriterien aktiv sind, oder
- ein klarer Blocker besteht, der ohne fachliche Änderung, Teilprozessbildung oder anderes Rendering nicht lösbar ist.

Führe normalerweise maximal 5 automatische Verbesserungszyklen aus. Bei weiteren notwendigen Schritten dokumentiere den Rest als Handlungsempfehlung.

### Schritt 10: Abschlussbericht

Der Abschlussbericht muss enthalten:

- Status: bestanden / nicht bestanden
- Score: x/10
- geprüfte Dateien
- erzeugte Vorschau-/Bilddateien
- angewendete Prüfschritte
- Bewertung der Ausgabeseitenwirkung, falls PDF/PNG/SVG vorhanden
- gefundene Probleme
- vorgenommene Änderungen
- Restprobleme
- Empfehlungen
- klare Aussage, ob das Qualitäts-Gate von 9,5 erreicht wurde

Nutze für den Bericht die Vorlage `assets/report_template.md`.

## Ausgabeformat

Wenn bestanden:

```markdown
# BPMN-Optikprüfung

Status: bestanden
Score: 9,6/10
Qualitäts-Gate: erreicht

## Geprüfte Dateien
- ...

## Wichtigste Feststellungen
- ...

## Durchgeführte Verbesserungen
- ...

## Resthinweise
- ...
```

Wenn nicht bestanden:

```markdown
# BPMN-Optikprüfung

Status: nicht bestanden
Score: 7,2/10
Qualitäts-Gate: nicht erreicht

## Blocker
- ...

## Notwendige Änderungen
- ...

## Warum keine Freigabe möglich ist
- ...
```

## Typische Codex-Aufträge mit diesem Skill

```text
$bpmn-optik-pruefer Prüfe process.bpmn optisch, erzeuge eine SVG-Vorschau und verbessere die BPMN-DI, bis mindestens 9,5/10 erreicht sind.
```

```text
$bpmn-optik-pruefer Prüfe alle BPMN-Dateien im Ordner processes/ auf Lesbarkeit. Erstelle je Prozess einen Optikbericht und verbessere nur die Layoutinformationen.
```

```text
$bpmn-optik-pruefer Analysiere dieses gerenderte BPMN-PNG und die zugehörige XML. Melde alle Layoutprobleme und schlage konkrete DI-Änderungen vor.
```

## Abgrenzung

Dieser Skill ersetzt nicht den MD-Reviewer und nicht den XML-Prüfer. Er beginnt idealerweise erst, nachdem die fachliche Prozessbeschreibung und die BPMN-Logik grundsätzlich korrekt sind. Wenn während der Optikprüfung fachliche oder logische Fehler auffallen, dokumentiere sie, aber löse sie nicht stillschweigend im Layoutschritt.
