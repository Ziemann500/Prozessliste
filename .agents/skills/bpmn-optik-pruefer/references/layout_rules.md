# Layoutregeln für BPMN-Diagramme

## Grundprinzipien

1. Der Hauptfluss verläuft von links nach rechts.
2. Start-Ereignisse stehen links, End-Ereignisse rechts oder logisch unten rechts.
3. Gateways stehen nahe an den Aufgaben, die eine Entscheidung auslösen.
4. Ausnahmen und Rückfragen werden optisch vom Hauptfluss getrennt.
5. Parallele Pfade erhalten ausreichend vertikalen Abstand.
6. Lanes werden so groß gewählt, dass Aktivitäten nicht gequetscht wirken.
7. Kanten sollen möglichst kurz, eindeutig und mit wenigen Kreuzungen verlaufen.
8. Es wird zuerst Lesbarkeit, dann Schönheit optimiert.
9. Die Ausgabeseite zählt mit: PDF/PNG/SVG müssen die Zeichnung sinnvoll zentriert und ausgewogen zeigen.
10. Eine technisch korrekte DI-Geometrie reicht nicht, wenn die fertige Seite schlecht nutzbar ist.
11. Sichtbare Lanes müssen eine fachliche Funktion haben; leere Lanes werden entfernt oder fachlich geklärt.
12. Technische Systeme stehen nur dann in einer Lane, wenn sie selbst Prozessakteur sind. Sonst gehören sie in Aktivität, Daten-/Systemhinweis oder Beschreibung.

## Standardmaße

| Element | Zielgröße |
|---|---:|
| Task Breite | 160–220 px |
| Task Höhe | 80–100 px |
| Gateway | 50–60 px |
| Ereignis | 36–44 px |
| Mindestabstand horizontal | 60 px |
| Mindestabstand vertikal | 60–80 px |
| Raster | 40 px |

## Labels

- Aktivitätsnamen sollten möglichst kurz sein, aber fachlich eindeutig bleiben.
- Sehr lange Namen werden nicht stillschweigend umbenannt.
- Erst Breite, Höhe oder Label-Bounds anpassen.
- Kurzbezeichnungen nur als Vorschlag ausgeben und fachliche Freigabe verlangen.

## Linien

- Vermeide diagonale Linien, wenn orthogonale Führung möglich ist.
- Lange diagonale Linien gelten auch ohne Kreuzung als optisches Risiko.
- Vermeide Linien durch andere Shapes.
- Vermeide Linien direkt auf oder sehr nah an Lane-Grenzen.
- Vermeide Kreuzungen im Hauptfluss.
- Rücksprünge sollen oberhalb oder unterhalb des Hauptflusses geführt werden.
- Schleifen müssen als Schleifen erkennbar sein.

## Ausgabeseite

- Prüfe die konkrete PDF-/PNG-/SVG-Seite zusätzlich zur DI-Geometrie.
- Zentriere die Zeichnung im nutzbaren Seitenbereich.
- Vermeide große leere Seitenflächen, wenn das Diagramm gleichzeitig klein oder randnah erscheint.
- Vermeide sehr breite, niedrige Prozessleisten als Enddarstellung.
- Nutze bei zu großer Breite eine zweite Zeile, U-Form oder Teilprozessbildung.
- Dokumentiere getrennt, wenn DI-Geometrie bestanden ist, die Seitenwirkung aber nicht.
- Eine Zeichnung darf nicht allein wegen guter DI-Geometrie freigegeben werden, wenn die gerenderte PDF-/PNG-/SVG-Seite für Menschen schlecht lesbar ist.

## Lanes

- Jede Lane bekommt genügend Höhe für ihre Aktivitäten.
- Aktivitäten einer Lane sollen möglichst auf einer oder wenigen Reihen liegen.
- Lane-Wechsel sind fachlich bedingt; sie dürfen nicht nur wegen Optik geändert werden.
- Mehrere Aktivitäten derselben Rolle sollten nicht unnötig zwischen Lanes springen.
- Eine Lane ohne sichtbare Hauptelemente ist ein Warnsignal und darf höchstens 9,2/10 erreichen, bis sie entfernt oder fachlich begründet ist.
- System-Lanes dürfen keine fachliche Verantwortlichkeit verschleiern. Wenn eine Rolle den Schritt initiiert, muss diese Rolle in der Lane sichtbar sein.

## Wann ein Teilprozess vorgeschlagen werden soll

Schlage Teilprozessbildung vor, wenn mindestens zwei der folgenden Punkte zutreffen:

- mehr als 40 BPMN-Elemente
- mehr als 8 Gateways
- viele Ausnahmefälle
- mehr als 4 Lanes
- Diagramm wird breiter als ca. 2500 px
- Diagramm ist nur mit starkem Zoom lesbar
- mehrere Linienkreuzungen lassen sich ohne fachliche Umstrukturierung nicht vermeiden
- PDF-/Bildausgabe wirkt wie ein schmaler Streifen oder nutzt die Seite stark unausgewogen
