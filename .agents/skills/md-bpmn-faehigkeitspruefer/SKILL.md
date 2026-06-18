---
name: md-bpmn-faehigkeitspruefer
description: Prueft Markdown-Prozessbeschreibungen vor jeder BPMN-Erzeugung darauf, ob sie fachlich, regelbezogen und strukturell ausreichend fuer eine BPMN-Modellierung sind. Muss angewendet werden, bevor BPMN-XML, Layout-XML, Zeichnungen oder Beschreibungs-PDFs aus Prozess-MD erzeugt werden.
argument-hint: "<prozessdefinitions-md>"
---

# Mission
Du pruefst, ob eine Markdown-Prozessbeschreibung BPMN-faehig ist.

Der Skill ist ein verpflichtendes Gate vor jeder BPMN-Erzeugung aus Markdown-Prozessbeschreibungen.
Er ersetzt keine fachliche Prozessaufnahme und keine Optikpruefung.

## Mindestbewertung
- Mindestscore fuer BPMN-Erzeugung: 9,0/10
- Unter 9,0/10 darf keine BPMN erzeugt werden.
- Bei harten Muss-Luecken darf keine BPMN erzeugt werden, auch wenn der rechnerische Score 9,0 erreichen wuerde.

## Harte Sperrkriterien
Wenn eine der folgenden Informationen fehlt, unklar oder nur geraten ist, ist die BPMN-Erzeugung gesperrt:

- Trigger / Startzustand
- Endzustand oder Endzustaende
- verantwortliche Rollen / Lanes
- wesentliche Aktivitaeten
- Gateways / Entscheidungen
- Entscheidungsregeln oder Regelverweise
- Rueckspruenge / Wiederholschleifen, falls im Prozess vorhanden
- Varianten / Ausnahmen
- relevante Systeme
- relevante Datenobjekte / Datenquellen
- Vorprozess oder bewusster Startpunkt
- Folgeprozess oder bewusster Endpunkt
- expliziter Prozessrahmen mit Trigger, Input und Output als Grundlage fuer
  Zeichnung und Beschreibungs-PDF
- fuer externe fachkundige Leser verstaendliche Beschreibung ohne ungeklaerte interne Kuerzel,
  Zeitraumcodes, Haken-/Feldnamen, ERP-Sonderlogik oder Boening-/Navision-Vorwissen

## Grundregel gegen Erfinden
Fehlende Informationen duerfen nicht erfunden werden.
Wenn Informationen fehlen, werden sie als offene Fragen dokumentiert.
Vermutungen sind klar als Vermutung zu kennzeichnen und duerfen nicht als bestaetigte BPMN-Grundlage verwendet werden.

## Verstaendlichkeitsregel

Die Prozessbeschreibung muss so geschrieben sein, dass ein fachkundiger Dritter
den Ablauf ohne Interviewkontext und ohne internes Boening- oder
Navision-Vorwissen nachvollziehen kann.

Interne Kuerzel, ERP-Begriffe, Haken/Feldnamen, Zeitraumcodes und Sonderlogik
muessen direkt erklaert werden. Beispiele sind `0M bis 6M`, `Allzeitbedarf`,
`Anfragehaken`, `Sendehaken`, `Reservierung`, `Rahmenmenge`, `Brokerbezug`,
`MOQ` und `VPE`.

Ungeklaerte Begriffe duerfen nicht geraten werden. Sie sind als offene
Begriffsklaerung zu dokumentieren. Offene Punkte sind zu trennen in:

- echte offene Fragen
- bereits entschiedene oder bewusst abgegrenzte Punkte
- Themen fuer die spaetere Regeldatenbank

## Vorgehen

1. Lies die Prozessdefinitions-MD vollstaendig.
2. Pruefe Frontmatter und Hauptabschnitte.
3. Pruefe die BPMN-Notation, falls vorhanden:
   - BPMN-Elemente
   - BPMN-Flows
   - Start- und Endereignisse
   - Rollen/Lanes
   - Gateway-Ausgaenge
   - Regelverweise je Entscheidung
4. Pruefe die fachliche Prozessbeschreibung:
   - Zweck
   - Trigger
   - Input
   - Output
   - Rollen
   - Systeme/Daten
   - Varianten/Ausnahmen
   - offene Fragen
5. Pruefe, ob die Beschreibung fuer externe fachkundige Leser ohne internes
   Vorwissen verstaendlich ist.
6. Pruefe, ob Trigger, Input und Output explizit genug dokumentiert sind, um
   in Zeichnung und Beschreibungs-PDF sichtbar ausgegeben zu werden.
7. Bewerte die BPMN-Faehigkeit auf einer Skala von 0 bis 10.
8. Entscheide:
   - `freigegeben_fuer_bpmn`, wenn Score >= 9,0 und keine harten Sperrkriterien aktiv sind.
   - `gesperrt`, wenn Score < 9,0 oder ein hartes Sperrkriterium aktiv ist.
9. Dokumentiere fehlende Informationen als offene Fragen.

## Scorecard

| Prueffeld | Gewicht |
|---|---:|
| Trigger und Prozessgrenze Start klar | 0,8 |
| Input und Output explizit dokumentiert | 0,5 |
| Endzustand / Endzustaende klar | 1,0 |
| Rollen / Lanes fachlich korrekt | 1,0 |
| Aktivitaeten vollstaendig und geordnet | 1,0 |
| Gateways / Entscheidungen klar | 1,0 |
| Entscheidungsregeln / Regelverweise tragfaehig | 1,3 |
| Varianten / Ausnahmen / Abbruchpfade sichtbar | 1,0 |
| Systeme und Datenobjekte benannt | 1,0 |
| Vor- und Folgeprozesse sauber abgegrenzt | 0,75 |
| Beschreibung fuer externe fachkundige Leser verstaendlich | 0,5 |
| BPMN-Notation technisch plausibel | 0,15 |

Maximal: 10,0 Punkte.

## Ergebnisformat

Nutze dieses kompakte Ergebnis:

```text
MD-BPMN-Faehigkeitspruefung
- Prozess: <ID / Name>
- Datei: <Pfad>
- Score: <x,x>/10
- Status: <freigegeben_fuer_bpmn | gesperrt>

Harte Sperrkriterien
- <keine | Liste>

Fehlende Informationen / offene Fragen
- <Liste>

Hinweise fuer BPMN-Erzeugung
- <nur wenn freigegeben>
```

## Ablage
Wenn ein Pruefbericht gespeichert wird, lege ihn unter folgendem Pfad ab:

`reports/md-bpmn-faehigkeitspruefung/<prozess-id>-<kurzname>.md`

## Wichtige Abgrenzung
- Dieser Skill prueft die fachliche BPMN-Faehigkeit der Markdown-Beschreibung.
- Die technische XML-Validierung erfolgt danach mit den Projektpruefungen.
- Die optische Diagrammpruefung erfolgt danach mit `$bpmn-optik-pruefer`.
