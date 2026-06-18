# BPMN-Optikpruefung bestehender Diagramme

Status: nicht bestanden
Qualitaets-Gate 8/10: historisch nicht erreicht
Qualitaets-Gate 9,5/10: nicht erreicht

## 1. Gepruefte Dateien

| Prozess | BPMN-XML | Rendering / Vorschau | Statische DI-Pruefung |
|---|---|---|---|
| MW-001 Planungslauf durchfuehren | `prozessinventur/bpmn/xml/einkauf/MW-001-planungslauf-durchfuehren.bpmn` | `reports/bpmn-optik/MW-001.png` | `reports/bpmn-optik/MW-001.visual.md` |
| EK-001 Bestellvorschlag erzeugen | `prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn` | `reports/bpmn-optik/EK-001.png` | `reports/bpmn-optik/EK-001.visual.md` |
| EK-002 Bedarfe verteilen | `prozessinventur/bpmn/xml/einkauf/EK-002-bedarfe-verteilen.bpmn` | `reports/bpmn-optik/EK-002.png` | `reports/bpmn-optik/EK-002.visual.md` |
| EK-003 Einkaufsmenge festlegen | `prozessinventur/bpmn/xml/einkauf/EK-003-einkaufsmenge-festlegen.bpmn` | `reports/bpmn-optik/EK-003.png` | `reports/bpmn-optik/EK-003.visual.md` |

## 2. Pruefmethode

- Skill: `$bpmn-optik-pruefer`
- Statische DI-Pruefung: ja, mit `bpmn_visual_static_check.py`
- Ergebnis statische DI-Pruefung: alle vier Diagramme nicht bestanden, weil die BPMN-Modell-XML bewusst keine BPMN-DI-Layoutinformationen enthaelt.
- Visuelle Bildpruefung: ja, anhand der vorhandenen PDF-Renderings, gerendert als PNG-Vorschau.
- Rendering-Werkzeug: vorhandene Projekt-PDFs, daraus PNG-Vorschau mit PyMuPDF.
- Anzahl Verbesserungszyklen: 0

## 3. Bewertung

| Prozess | Score | Status | Hauptgrund |
|---|---:|---|---|
| MW-001 | 5.5/10 | nicht bestanden | fehlende BPMN-DI, Text-/Linienueberlappungen, unruhiger Fehlerpfad |
| EK-001 | 5.8/10 | nicht bestanden | fehlende BPMN-DI, unlesbarer/ueberdeckter Fehlerpfad, Endevent-Label ueberlappt |
| EK-002 | 6.2/10 | nicht bestanden | fehlende BPMN-DI, enge Hauptpfad-Labels, Endevent-Label und Task-/Pfeilnaehe rechts |
| EK-003 | 6.6/10 | nicht bestanden | fehlende BPMN-DI, zu enge Gateway-/Pfeilfuehrung, Rueckfragepfad rechts gequetscht |

Hinweis: Die Scores beruecksichtigen die vorhandenen PNG-Renderings. Die statische DI-Pruefung allein vergibt je Datei 4.5/10 und setzt wegen fehlender DI einen harten Maximalwert von 6.0. Da das Projekt bewusst separate PDF-Ansichten erzeugt, wurde zusaetzlich visuell bewertet; fuer eine formale Optikfreigabe nach Skill reicht das trotzdem nicht.

## 4. Gefundene Probleme

- Keine BPMN-DI-Layoutinformationen in den Modell-XMLs: keine `BPMNShape`, `BPMNEdge`, `Bounds`, `waypoint`.
- Die vorhandenen PDF-Ansichten sind separate Renderings, aber keine importierbare BPMN-DI-Layoutquelle.
- Mehrere Texte liegen zu nah an Linien, Events oder Gateways.
- Labels an Endereignissen sind teilweise ueberdeckt oder zu nah am Kreis.
- Hauptfluss ist grundsaetzlich links nach rechts lesbar, aber auf einer A3-Seite sehr klein.
- Sehr viel ungenutzter Weissraum bei gleichzeitig kleinen Elementen.
- MW-001 und EK-001 haben sichtbare Ueberdeckungen im Fehler-/Ausnahmepfad.
- EK-002 war bisher als `zeichnung_geprueft_vorlaeufig` markiert, erreicht das neue Optik-Gate aber nicht.

## 5. Verbesserungsplan

1. Fuer jedes Diagramm eine echte BPMN-DI-Variante oder ein offizielles Layout-Artefakt erzeugen, das statisch pruefbar ist.
2. Taskbreiten auf 160 bis 220 px aequivalent vergroessern und lange Labels sauber umbrechen.
3. Endereignisse weiter von vorherigen Tasks abruecken; Event-Labels unterhalb oder rechts mit Abstand platzieren.
4. Gateway-Labels unterhalb der Gateways mit ausreichendem Abstand platzieren.
5. Ausnahme- und Rueckfragepfade vertikal staerker trennen, mindestens 80 px Abstand zum Hauptfluss.
6. Pfeile orthogonal fuehren und nicht durch Labels oder Shapes laufen lassen.
7. Canvas dichter nutzen: Diagramm groesser darstellen oder Seite passend beschneiden.
8. Danach statische DI-Pruefung und visuelle Bildpruefung wiederholen.

## 6. Restprobleme und Risiken

- Ohne BPMN-DI kann der Skill keine automatische Geometrieoptimierung der BPMN-XML durchfuehren.
- Eine reine PDF-Korrektur verbessert die Lesbarkeit, erzeugt aber kein importierbares BPMN-Layout.
- Die fachliche Modell-XML darf fuer Optikzwecke nicht inhaltlich veraendert werden.

## 7. Entscheidung

Keine der geprueften Darstellungen erreicht das aktuelle Qualitaets-Gate von 9,5/10.
Die bisherige fachliche Zeichnungspruefung von EK-002 ist als fachlicher Arbeitsstand nachvollziehbar, aber nicht als Optikfreigabe nach `$bpmn-optik-pruefer`.

Empfohlener naechster Schritt: zuerst EK-002 als Pilot mit separater BPMN-DI-Layout-XML verbessern, weil es bisher als geprueft markiert war. Die Layout-XML muss nach `$bpmn-optik-pruefer` mindestens 9,5/10 erreichen.
