---
id: EK-002
abteilung: Einkauf
prozessname: "Bedarfe verteilen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-002-bedarfe-verteilen.md"
inventur_status: beschrieben
definition_status: vorlaeufig_definiert
regel_status: vorlaeufig_angelegt
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaufsleiter"
letzte_aktualisierung: 2026-06-14
---

# Bedarfe verteilen - Prozessdefinition

## Hinweis
Diese Datei ist ein vorlaeufiger BPMN-faehiger Arbeitsstand aus der Inventurquelle.
Sie dient dazu, EK-002 als anzeigeunabhaengige BPMN-Modell-XML und als separate Lesedarstellung zu erzeugen.
Die fachliche Validierung am konkreten Beispiel steht noch aus.

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Letzte Interviewfrage: Wie werden Positionen im Quell-Bestellvorschlag in die Einkaeufer-Bestellvorschlaege verteilt?
- Naechste beste Frage: Mit EK-003 Einkaufsmenge festlegen fortfahren.
- Offene Muss-Fragen: keine fuer diese Arbeitsstufe

## Kurzdefinition
- Zweck: Arbeitspakete aus dem Bestellvorschlag werden den Einkaeufern zugewiesen.
- Startpunkt / Start-Event: Quell-Bestellvorschlag aus EK-001 liegt vor.
- Endpunkt(e) / End-Event(s): Bearbeitungspakete sind je Einkaeufer-Bestellvorschlag zugewiesen.
- Ergebnis / fachlicher Output: Zugewiesene Bearbeitungspakete je Einkaeufer.
- In Scope: Sichtung des Quell-Bestellvorschlags, Verteilung nach Warengruppe und Auslastung, manuelles Markieren/Kopieren in separate Bestellvorschlaege.
- Out of Scope: Einkaufsmenge festlegen, Anfrage, Bestellungsausloesung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Bestellvorschlag liegt vor und muss verteilt werden.
- Prozessgrenze Ende: Einkaeufer arbeiten mit ihren eigenen Bestellvorschlaegen weiter.
- Vorprozess(e): EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen.
- Folgeprozess(e): EK-003 Einkaufsmenge festlegen.
- Externe Pools / Partner: keine.
- Nachrichtenfluesse: keine externen Nachrichtenfluesse.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaufsleiter | Sichtet Quell-Bestellvorschlag, entscheidet Verteilung und kopiert Positionen in Einkaeufer-Bestellvorschlaege | ja | Navision Copy-Paste ist ERP-kritisch |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Quell-Bestellvorschlag sichten | Einkaufsleiter | Bestellvorschlagsliste aus EK-001 | zu verteilende Positionen |  | nein |
| t2 | Abwesenheit pruefen | Einkaufsleiter | Anwesenheit der Einkaeufer | Verteilvariante | REG-EK-002-003 | nein |
| t3 | Verteilung nach Warengruppe und Auslastung festlegen | Einkaufsleiter | Positionen, Warengruppe, Einschaetzung des Einkaufsleiters | Verteilentscheidung | REG-EK-002-001, REG-EK-002-002 | nein |
| t4 | Positionen fuer Einkaufsleiter-Bestellvorschlag kopieren | Einkaufsleiter | Elektronik und zugeteilter Rest-Anteil | Einkaufsleiter-Bestellvorschlag | REG-EK-002-001, REG-EK-002-002 | nein |
| t5 | Positionen fuer Einkaeufer-Bestellvorschlag kopieren | Einkaufsleiter | Mechanik und zugeteilter Rest-Anteil | Einkaeufer-Bestellvorschlag | REG-EK-002-001, REG-EK-002-002 | nein |
| t6 | Gesamte Bearbeitung anderem Einkaeufer zuweisen | Einkaufsleiter | Abwesenheit eines Einkaeufers | ein Einkaeufer bearbeitet alle Positionen | REG-EK-002-003 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Einkaeufer abwesend? | Einkaufsleiter | REG-EK-002-003 | ja -> gesamte Bearbeitung anderem Einkaeufer zuweisen; nein -> normale Verteilung festlegen | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Bestellvorschlaege | Quell- und Ziel-Bestellvorschlaege verwalten | Navision | Einkauf | ja |
| Datenobjekt | Quell-Bestellvorschlag | Ausgangsliste zu verteilen | EK-001 | EK-002 | ja |
| Datenobjekt | Bestellvorschlag-Name/-ID je Einkaeufer | Ziel der manuellen Zuordnung | Navision | EK-002 / EK-003 | ja |
| Datenobjekt | Warengruppe | Verteilregel Elektronik/Mechanik/Rest | Artikel-/Bedarfsdaten | Einkaufsleiter | ja |
| Datenobjekt | Einschaetzung Auslastung | Verteilung des Rest-Anteils | Einschaetzung des Einkaufsleiters | Einkaufsleiter | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Normalverteilung | beide Einkaeufer verfuegbar | Elektronik an Einkaufsleiter, Mechanik an zweiten Einkaeufer, Rest nach Auslastung | Bearbeitungspakete verteilt | REG-EK-002-001, REG-EK-002-002 | nein |
| var2 | Abwesenheit | Einkaeufer krank oder abwesend | anderer Einkaeufer uebernimmt gesamte Bearbeitung | alle Positionen einem Bearbeiter zugewiesen | REG-EK-002-003 | nein |
| ex1 | Copy-Paste-Fehler / falsch verteilte Zeilen | Einkaeufer merkt falsche Zuordnung und meldet sie an den Einkaufsleiter | Einkaufsleiter ruft Bestellvorschlag erneut auf, loescht falsch verteilte Zeilen und kopiert sie ggf. neu um | falsche Verteilung ist bereinigt oder neu zugeordnet | REG-EK-002-004 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-002-regeln.md`
- Regel-IDs: REG-EK-002-001, REG-EK-002-002, REG-EK-002-003, REG-EK-002-004

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Quell-Bestellvorschlag liegt vor | Einkaufsleiter |  | Folge aus EK-001 |
| t1 | userTask | Quell-Bestellvorschlag sichten | Einkaufsleiter |  | Einkaufsleiter sichtet die Liste |
| t2 | userTask | Abwesenheit pruefen | Einkaufsleiter | REG-EK-002-003 | Pruefung, ob normal verteilt werden kann |
| gw1 | exclusiveGateway | Einkaeufer abwesend? | Einkaufsleiter | REG-EK-002-003 | Abwesenheitsvariante |
| t3 | businessRuleTask | Verteilung nach Warengruppe und Auslastung festlegen | Einkaufsleiter | REG-EK-002-001, REG-EK-002-002 | Elektronik, Mechanik, Rest |
| t4 | manualTask | Positionen fuer Einkaufsleiter-Bestellvorschlag kopieren | Einkaufsleiter | REG-EK-002-001, REG-EK-002-002 | manuelles Markieren und Kopieren |
| t5 | manualTask | Positionen fuer Einkaeufer-Bestellvorschlag kopieren | Einkaufsleiter | REG-EK-002-001, REG-EK-002-002 | manuelles Markieren und Kopieren |
| t6 | manualTask | Gesamte Bearbeitung anderem Einkaeufer zuweisen | Einkaufsleiter | REG-EK-002-003 | Abwesenheitsfall |
| end_ok | endEvent | Bearbeitungspakete sind verteilt | Einkaufsleiter |  | Folgeprozess EK-003 |
| end_absence | endEvent | Gesamte Bearbeitung ist zugewiesen | Einkaufsleiter |  | Abwesenheitsvariante |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | gw1 |  |  |
| f4 | gw1 | t6 | ja | ein Einkaeufer ist krank oder abwesend |
| f5 | t6 | end_absence |  |  |
| f6 | gw1 | t3 | nein | beide Einkaeufer sind verfuegbar |
| f7 | t3 | t4 |  |  |
| f8 | t4 | t5 |  |  |
| f9 | t5 | end_ok |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-14
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-14 durch Import mit `bpmn-moddle`, 0 Warnungen
- PDF aus XML erzeugt am: 2026-06-14
- Lesbare PDF-Datei: `prozessinventur/bpmn/zeichnungen/einkauf/EK-002-bedarfe-verteilen-lesbar.pdf`
- Werkzeug / Import: `scripts/render_ek002_xml_clean_pdf.py`
- Import erfolgreich: technisch gerendert, fachliche Pruefung offen
- Zeichnung fachlich geprueft durch: Thomas am 2026-06-14 als fachlicher Arbeitsstand
- Optikpruefung nach `$bpmn-optik-pruefer`: PDF/PNG-Lesedarstellung wurde am 2026-06-14 nach alter 8,0-Regel verbessert, Score 8.5/10. Nach neuer Projektregel ist dies keine Freigabe; erforderlich ist eine separate BPMN-DI-Layout-XML mit mindestens 9,5/10.
- Optikbericht: `reports/bpmn-optik/optikverbesserung-bestehende-diagramme-2026-06-14.md`
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-14
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-002-bedarfe-verteilen-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung Layout-XML nach `$bpmn-optik-pruefer`: bestanden am 2026-06-14, Score 10.0/10; Pfeilanschluesse und No-Gap-Kontakt zu Ereigniskreisen geprueft
- Optikbericht 9,5: `reports/bpmn-optik/EK-002-bedarfe-verteilen-layout.no-gap.visual.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-002-bedarfe-verteilen-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-002-bedarfe-verteilen-layout.no-gap.svg`
- BPMN-Tool-Konformitaet Layout-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 1 Diagramm.
- Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-2026-06-15.md`
- Offene Diagrammprobleme: Die statische DI-Pruefung meldet keine Layoutprobleme; das 9,5-Gate ist erreicht.

## Offene Fragen
- Konkreter Tagesfall wird fuer diese Inventurstufe nicht benoetigt; Ablauf wird seit Jahren praktiziert.
- Auslastung wird nach Einschaetzung des Einkaufsleiters entschieden; keine separate Hilfsliste dokumentiert.
- Korrekturfall falsch verteilter Zeilen wird nicht als eigener BPMN-Pfad benoetigt; dokumentierte Ausnahme reicht fuer diese Arbeitsstufe.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer Arbeitsstand bestaetigt
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [x] BPMN-Zeichnung fachlich fuer Arbeitsstand geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
