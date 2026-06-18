# Beispielprompts für den BPMN-Optik-Prüfer

## Einzelprozess prüfen

```text
$bpmn-optik-pruefer Prüfe processes/bestellmenge-festlegen.bpmn optisch. Erzeuge eine SVG-Vorschau, führe die statische DI-Prüfung aus und verbessere nur die Layoutinformationen, bis mindestens 8/10 erreicht sind.
```

## Viele Prozesse prüfen

```text
$bpmn-optik-pruefer Prüfe alle BPMN-Dateien im Ordner processes/ auf optische Qualität. Erstelle je Datei einen Markdown-Prüfbericht und eine SVG-Vorschau. Verändere fachliche Logik nicht.
```

## Nur Bericht, keine Änderungen

```text
$bpmn-optik-pruefer Prüfe diese BPMN-Datei optisch, aber ändere nichts. Gib Score, Sperrkriterien und konkrete Verbesserungsvorschläge aus.
```

## Layoutverbesserung nach XML-Prüfer

```text
Der XML-Prüfer ist bestanden. $bpmn-optik-pruefer Optimiere jetzt die BPMN-DI so, dass das Diagramm workshopfähig ist und mindestens 8/10 erreicht.
```
