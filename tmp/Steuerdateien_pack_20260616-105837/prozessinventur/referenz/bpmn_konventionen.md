# BPMN-Konventionen fuer Prozessdefinitionen

## Ziel
Jede Prozessdefinitionsdatei muss aus sich heraus so strukturiert sein, dass daraus eine BPMN-konforme Prozessnotation erzeugt werden kann.
Freitext reicht nicht aus.

## Grundregeln
1. Ein Markdown-Dokument beschreibt genau einen Prozess.
2. Jeder Prozess hat mindestens ein Start-Event und mindestens ein End-Event.
3. Start-Events haben keine eingehenden Sequence-Flows.
4. End-Events haben keine ausgehenden Sequence-Flows.
5. Jede Aktivitaet hat mindestens eine Rolle oder Lane.
6. Jede Aktivitaet ist als Verb-Objekt formuliert, z. B. `Angebot pruefen`.
7. Gateways sind echte Entscheidungen, keine Arbeitsschritte.
8. Exklusive Gateways werden als Frage formuliert und alle ausgehenden Flows tragen eine Bedingung oder ein Label.
9. Parallel-Gateways werden nur fuer echte parallele Pfade verwendet und nach Moeglichkeit wieder zusammengefuehrt.
10. Jeder Sequence-Flow referenziert genau ein existierendes Quell- und Zielelement.
11. Es gibt keine losen Aktivitaeten ohne eingehenden und ausgehenden Flow.
12. Ausnahmen und Eskalationen werden als eigene Pfade, Ereignisse oder Endzustand modelliert.
13. Fachliche Regeln werden ueber Regel-IDs referenziert und nicht mehrfach als Freitext dupliziert.
14. BPMN ist keine Regeldatenbank. Es zeigt Entscheidungspunkte, Rollen und Ablaufwirkung; beliebig detaillierte Regeln werden nach Erstellung aller vorgesehenen Zeichnungen in der Regeldatenbank gepflegt.
15. Das Regel-Gate vor BPMN verlangt nur, dass die im BPMN sichtbaren Entscheidungen fachlich tragfaehig referenziert sind. Es verlangt nicht, dass alle spaeter moeglichen Detailregeln vollstaendig erhoben sind.
16. Masken- oder Klicklogik wird nicht modelliert, ausser sie ist fachlich oder ERP-kritisch.
17. Datenobjekte und Nachrichten werden nur erfasst, wenn sie fachliche Bedeutung fuer Entscheidung, Nachweis, Uebergabe oder Fehlerbehandlung haben.
18. Die zuerst erzeugte BPMN-XML ist anzeigeunabhaengig: Sie enthaelt das fachliche Prozessmodell, aber keine verbindliche Diagramm-Anordnung.
19. Diagramm-Layout, PDF-Export und optische Korrekturen sind eigene Darstellungen und duerfen die fachliche BPMN-Modell-XML nicht unbemerkt veraendern.
20. Fuer freizugebende Diagramme wird nach der Modell-XML eine separate BPMN-Layout-XML mit BPMN-DI, Bounds, Waypoints und Label-Bounds erzeugt. Ablage: `prozessinventur/bpmn/layout_xml/<abteilung>/`.
21. Die BPMN-Layout-XML darf nur Layoutinformationen ergaenzen oder verbessern; fachliche Prozesslogik, Reihenfolge, Rollen und Gateways bleiben aus der Modell-XML abgeleitet.
22. Ereignisse und Gateways behalten symbolgerechte Bounds: Ereignisse kreisfoermig/quadratisch, Gateways rautenfoermig/quadratisch. Lange Namen werden ueber `bpmndi:BPMNLabel` mit eigenen Label-Bounds lesbar gemacht, nicht durch verbreiterte Kreis- oder Gateway-Bounds.
23. Sequenzfluss-Waypoints muessen am sichtbaren Symbolrand beginnen bzw. enden. Pfeile, die den Kreis, die Raute oder die Aufgabe optisch verfehlen, sind ein Layoutfehler. Zwischen Ereigniskreis und Pfeilspitze darf kein sichtbarer Spalt bleiben.
24. Lanes muessen verantwortliche Rollen oder Organisationseinheiten sein; technische Systeme duerfen nur dann Lane sein, wenn sie selbst der ausfuehrende Prozessakteur sind. Sonst gehoert das System in Aktivitaet, Daten/System-Tabelle oder Beschreibung.
25. Jede erzeugte BPMN-XML muss vor Nutzung mindestens gegen die Projekt-BPMN-Basisregeln validiert werden.
26. Vor finaler Freigabe ist zusaetzlich eine BPMN-2.0-Konformitaetspruefung durch XSD-Validierung oder Import in ein BPMN-Werkzeug erforderlich.
27. Regel-IDs in der BPMN-MD duerfen vorlaeufig sein, aber vor der BPMN-Erzeugung muessen die entscheidungsrelevanten Regeln fachlich ausreichend beschrieben sein. Pflicht sind mindestens Entscheidungsstelle, Bedingung, Datenbasis, Owner, Ergebnis im Prozess und offene Restfrage.
28. Bei jeder Pruefung oder Verbesserung von BPMN-Diagrammen ist zwingend der Skill `$bpmn-optik-pruefer` zu verwenden. Ist der Skill nicht verfuegbar, ist die optische Diagrammpruefung blockiert und darf nicht durch eine freie Sichtpruefung ersetzt werden.
29. Der Skill darf erst enden, wenn die Optikbewertung mindestens 9,5/10 erreicht oder ein harter Blocker dokumentiert ist. Unter 9,5/10 ist kein Diagramm optisch freigegeben.
30. Neue BPMN-XML, Layout-XML, PDF-Exporte und Zeichnungen duerfen erst erzeugt werden, wenn der Prozess fachlich vollstaendig genug ist und die fuer Gateways/Entscheidungen relevanten Regeln ausreichend dokumentiert sind.
31. Vor BPMN-Erzeugung muss geprueft werden, dass keine zentralen offenen Muss-Fragen zu Trigger, Prozessende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen, Folgeprozess oder entscheidungsrelevanten Regeln bestehen.
32. Die Regeldatei muss vor BPMN mindestens jede verwendete Entscheidungsstelle mit Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis im Prozess und offenen Restfragen enthalten. Reine Platzhalterregeln reichen nicht.
33. Zu jeder freizugebenden Zeichnung wird ein separates Beschreibungs-PDF erzeugt. Quelle ist die Prozessdefinitions-MD; die freigegebene PDF-Zeichnung wird im Beschreibungs-PDF mitgefuehrt. Ablage: `prozessinventur/bpmn/beschreibungen/<abteilung>/`.
34. Das Beschreibungs-PDF muss den fachlichen Prozess so beschreiben, dass ein fachkundiger Dritter den Ablauf ohne Kenntnis der Interviews verstehen kann. Es darf keine reine Tabellen- oder MD-Zusammenfassung sein.
35. Pflicht ist eine Schritt-fuer-Schritt-Beschreibung in normaler Sprache. Je Schritt muss erkennbar sein: wer handelt, was fachlich passiert, welche Eingabe genutzt wird, welches Ergebnis entsteht und welcher Folgeschritt oder welche Entscheidung daraus entsteht.
36. Entscheidungen werden als fachliche Fragen beschrieben. Je Ausgang muss beschrieben sein, was bei diesem Ergebnis passiert und welche Regel-ID bzw. welcher Regelverweis dafuer gilt.
37. Das Beschreibungs-PDF enthaelt mindestens Prozess-ID/name, Zweck, Start/Ende, Vor-/Folgeprozess, Rollen/Lanes, eine fuer Dritte lesbare Ablaufbeschreibung, Gateways/Entscheidungen mit Regelverweisen, Varianten/Ausnahmen, offene Restfragen, technische Pruefstaende und die BPMN-Zeichnung.
38. Das Beschreibungs-PDF ist keine Detailregeldatenbank und keine Masken-/Klickanleitung. Detailregeln werden weiterhin nach Erstellung aller vorgesehenen Zeichnungen in der Regeldatenbank gepflegt.

## Erlaubte BPMN-Elementtypen in der BPMN-MD-Notation
- `startEvent`
- `endEvent`
- `task`
- `userTask`
- `manualTask`
- `serviceTask`
- `businessRuleTask`
- `sendTask`
- `receiveTask`
- `exclusiveGateway`
- `parallelGateway`
- `inclusiveGateway`
- `intermediateCatchEvent`
- `intermediateThrowEvent`

## BPMN-MD-Notation
Jede Prozessdefinitionsdatei enthaelt unter `## BPMN-Notation` mindestens diese Tabellen.

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | <Startausloeser> | <Rolle/Lane> |  |  |
| t1 | userTask | <Aktivitaet> | <Rolle/Lane> | REG-... |  |
| gw1 | exclusiveGateway | <Entscheidungsfrage?> | <Rolle/Lane> | REG-... |  |
| end_ok | endEvent | <Endzustand> | <Rolle/Lane> |  |  |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | gw1 |  |  |
| f3 | gw1 | end_ok | ja | <Bedingung> |

## XML-Erzeugung
Vor jeder XML-Erzeugung gilt als harte Vorbedingung:

- Prozessdefinition fachlich vollstaendig genug fuer Modellierung.
- Offene Fragen betreffen nur Restdetails, nicht Start, Ende, Rollen, Gateways, Hauptaktivitaeten, Varianten, Ausnahmen oder Folgeprozess.
- Regeldatei enthaelt fuer alle BPMN-Gateways und entscheidungsrelevanten Aktivitaeten mindestens Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis und Restfragen.
- Prozessdefinition und Regeldatei sind als bereit fuer BPMN markiert.
- Nach bestandenem Prozess- und Regel-Gate ist keine zusaetzliche manuelle Freigabe fuer die BPMN-Erzeugung erforderlich.
- Die detaillierte Regeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet; vor der Zeichnung ist nur das Mindestniveau fuer die modellierten Entscheidungen erforderlich.

Aus der BPMN-MD-Notation wird zuerst eine anzeigeunabhaengige Modell-XML erzeugt:

```bash
python scripts/bpmn_from_process_md.py prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md --out prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn
```

Diese XML ist die fachliche Modellquelle. Sie soll nicht wegen optischer Diagrammwuensche angepasst werden.

Erst nach der Modell-XML wird bei Bedarf eine separate Layout-XML mit BPMN-DI erzeugt. Diese Datei ist die Layoutquelle fuer optische Pruefung und Werkzeugimport, nicht die fachliche Modellquelle:

```bash
python scripts/bpmn_from_process_md.py prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md --out prozessinventur/bpmn/layout_xml/einkauf/EK-001-bestellvorschlag-generieren-layout.bpmn --with-di
```

Die Modell-XML unter `prozessinventur/bpmn/xml/<abteilung>/` wird dadurch nicht ueberschrieben.

Nach PDF-Zeichnung und bestandener Optikpruefung wird ein separates
Beschreibungs-PDF aus der Prozessdefinitions-MD und der geprueften
Zeichnungs-PDF erzeugt. Das PDF muss eine fachlich lesbare
Schritt-fuer-Schritt-Beschreibung enthalten und nicht nur die MD-Tabellen
wiedergeben:

```bash
python scripts/generate_bpmn_description_pdf.py prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md --diagram prozessinventur/bpmn/zeichnungen/einkauf/EK-001-bestellvorschlag-generieren-layout-95.pdf --out prozessinventur/bpmn/beschreibungen/einkauf/EK-001-bestellvorschlag-generieren-beschreibung.pdf
```

Vorher muss validiert werden:

```bash
python scripts/bpmn_from_process_md.py --validate-only prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md
```

Nach der XML-Erzeugung muss die XML selbst geprueft werden:

```bash
python scripts/validate_bpmn_xml.py prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn
```

Diese Projektpruefung ist eine technische Mindestpruefung. Sie ersetzt keine
vollstaendige offizielle BPMN-2.0-XSD-Pruefung und keine fachliche Abnahme.

## Abnahmekriterien fuer `bpmn_status: xml_generiert`
- Prozessdefinition vor XML-Erzeugung als vollstaendig genug fuer BPMN markiert.
- Regeldatei vor XML-Erzeugung ausreichend fuer die modellierten Entscheidungen dokumentiert.
- Validierung ohne Fehler.
- XML-Datei existiert unter `prozessinventur/bpmn/xml/<abteilung>/`.
- Mindestens Start, End, Aktivitaeten, Gateways und Sequence-Flows sind importierbar.
- Keine offenen Muss-Fragen zur BPMN-Struktur.
- Die XML ist modell-/anzeigeunabhaengig erzeugt und enthaelt keine verbindlichen Layoutinformationen.
- `scripts/validate_bpmn_xml.py <xml-datei>` wurde ohne Fehler ausgefuehrt.

## Abnahmekriterien fuer `bpmn_status: layout_xml_95_geprueft`
- Prozess- und Regel-Gate fuer BPMN-Erzeugung war vor Erzeugung bestanden.
- Separate BPMN-Layout-XML existiert unter `prozessinventur/bpmn/layout_xml/<abteilung>/`.
- Layout-XML wurde gegen die Projekt-BPMN-Basisregeln validiert.
- Layout-XML importiert in ein BPMN-Werkzeug oder besteht die vereinbarte Tool-/XSD-Pruefung.
- Optikpruefung nach `$bpmn-optik-pruefer` erreicht mindestens 9,5/10.
- Keine harten Sperrkriterien aus der Scorecard sind aktiv.
- Pfeilanfang und Pfeilende treffen den sichtbaren Rand von Ereignissen, Gateways und Aufgaben.
- Zwischen Ereigniskreis und Pfeilspitze bleibt kein sichtbarer Spalt.
- Ereignis- und Gateway-Bounds sind symbolgerecht; lange Labels nutzen separate BPMNLabel-Bounds.
- Abweichungen und Restpunkte wurden in der Prozessdefinitionsdatei dokumentiert.
- Separates Beschreibungs-PDF aus Prozessdefinitions-MD plus Zeichnungs-PDF existiert unter `prozessinventur/bpmn/beschreibungen/<abteilung>/` und enthaelt eine fuer Dritte verstaendliche Schritt-fuer-Schritt-Beschreibung.

## Abnahmekriterien fuer finale BPMN-Freigabe
- Projekt-BPMN-Basispruefung ohne Fehler.
- Offizielle BPMN-2.0-XSD-Pruefung oder erfolgreicher Import in ein BPMN-Werkzeug.
- Separate BPMN-Layout-XML mit Optikbewertung mindestens 9,5/10.
- Fachliche Pruefung durch verantwortliche Rolle.
- Offene Modellierungsfragen sind geschlossen oder bewusst als Restpunkt dokumentiert.
- Separates Beschreibungs-PDF zur Zeichnung ist vorhanden, beschreibt den fachlichen Ablauf schrittweise und verweist auf den dokumentierten Regelstand.
