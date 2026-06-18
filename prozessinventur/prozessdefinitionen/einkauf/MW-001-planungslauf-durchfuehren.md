---
id: MW-001
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
prozessname: "Planungslauf durchfuehren"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/MW-001-planungslauf-durchfuehren.md"
inventur_status: beschrieben
definition_status: vorlaeufig_definiert
regel_status: vorlaeufig_angelegt
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "System / Materialwirtschaft"
letzte_aktualisierung: 2026-06-15
---

# Planungslauf durchfuehren - Prozessdefinition

## Hinweis
Diese Datei ist ein vorlaeufiger BPMN-faehiger Arbeitsstand aus der Inventurquelle.
Sie dient dazu, eine erste importierbare BPMN-XML zu erzeugen.
Die fachliche Validierung der Zeichnung und die Detailregeln des Planungslaufs stehen noch aus.

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Letzte Interviewfrage: Was genau tut der ERP-Verantwortliche, wenn der naechtliche Planungslauf fehlgeschlagen ist?
- Naechste beste Frage: Welche Detailregeln nutzt der Planungslauf fuer die stueckgenaue Berechnung?
- Offene Muss-Fragen: genaue Berechnungslogik spaeter in Regeldatenbank, fachliche Pruefung der importierten BPMN-Zeichnung

## Kurzdefinition
- Zweck: Der naechtliche Planungslauf ermittelt Bedarfe und stellt sie als Grundlage fuer den Bestellvorschlag bereit.
- Startpunkt / Start-Event: Nachtlicher automatischer Planungslauf ist faellig.
- Endpunkt(e) / End-Event(s): Bedarfsergebnis ist fuer EK-001 verfuegbar oder Stoerung ist eskaliert.
- Ergebnis / fachlicher Output: Bedarfsspalten 0M bis 6M und Allzeitbedarf.
- In Scope: Nachtlauf, Auswertung der relevanten Datenbasis, Bedarfsermittlung, Bereitstellung an EK-001, Kontrolle des Laufstatus.
- Out of Scope: Bearbeitung des Bestellvorschlags, Mengenentscheidung, Anfrage, Bestellung, Detailberechnung der Bedarfsmengen.

## BPMN-Abgrenzung
- Prozessgrenze Start: automatischer Start des naechtlichen Planungslaufs in Navision.
- Prozessgrenze Ende: Bedarfsergebnis ist fuer EK-001 verfuegbar oder Stoerung ist zur Klaerung beim ERP-Verantwortlichen.
- Vorprozess(e): Bedarfserzeugung durch Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, bestehende Bestellungen, Lagerbestand, Wiederbeschaffungszeiten und Preisdatenbank.
- Folgeprozess(e): EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen.
- Externe Pools / Partner: keine.
- Nachrichtenfluesse: keine externen Nachrichtenfluesse; interne Uebergabe an EK-001.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Materialwirtschaft | Fachliche Verantwortung fuer den automatischen Planungslauf und das bereitgestellte Bedarfsergebnis | ja | Navision fuehrt den Lauf technisch aus |
| Einkaufsleiter / Leiter Projektierung | Laufstatus pruefen und Stoerung erkennen | nein | regelmaessige Kontrolle des ERP-Fensters |
| ERP-Verantwortlicher | Technische Stoerung klaeren und Ursache pruefen | nein | In der Regel laeuft der Planungslauf in der naechsten Nacht wieder |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Planungslauf automatisch starten | Materialwirtschaft | Nachtlicher Startzeitpunkt | Lauf ist gestartet |  | nein |
| t2 | Eingabedaten auswerten | Materialwirtschaft | Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, Bestellungen, Lagerbestand, Wiederbeschaffungszeiten, Preisdatenbank | auswertbare Datenbasis |  | nein |
| t3 | Bedarf stueckgenau berechnen | Materialwirtschaft | auswertbare Datenbasis | berechnetes Bedarfsergebnis | REG-MW-001-001 | ja |
| t4 | Bedarfsspalten bereitstellen | Materialwirtschaft | berechnetes Bedarfsergebnis | Spalten 0M bis 6M und Allzeitbedarf | REG-MW-001-002 | nein |
| t5 | Bedarfsergebnis an EK-001 uebergeben | Materialwirtschaft | Bedarfsspalten | Grundlage fuer Bestellvorschlag |  | nein |
| t6 | Laufstatus kontrollieren | Einkaufsleiter / Leiter Projektierung | Meldung letzter Planungslauf, ERP-Fenster fuer Nachtlaeufe | Erfolg oder Stoerung erkannt |  | nein |
| t7 | ERP-Verantwortlichen informieren | Einkaufsleiter / Leiter Projektierung | erkannte Stoerung | Stoerung ist eskaliert |  | nein |
| t8 | Stoerungsursache pruefen | ERP-Verantwortlicher | eskalierte Stoerung | Ursache ist geprueft; naechster Nachtlauf wird erwartet |  | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Lauf erfolgreich? | Materialwirtschaft |  | ja -> Bedarfsspalten bereitstellen; nein -> Laufstatus kontrollieren | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Planungslauf | fuehrt Bedarfsermittlung aus | ERP | Materialwirtschaft / Einkauf | ja |
| Datenobjekt | Verkaufsauftraege | Bedarfsermittlung | Navision | Planungslauf | ja |
| Datenobjekt | Fertigungsauftraege | Bedarfsermittlung | Navision | Planungslauf | ja |
| Datenobjekt | Sicherheitsbestaende | Bedarfsermittlung | Artikelstamm / Navision | Planungslauf | ja |
| Datenobjekt | bestehende Bestellungen | offene Bestellmengen beruecksichtigen | Navision | Planungslauf | ja |
| Datenobjekt | Lagerbestand | freie oder vorhandene Menge beruecksichtigen | Navision | Planungslauf | ja |
| Datenobjekt | Wiederbeschaffungszeiten | zeitliche Bedarfseinordnung | Artikelstamm / Navision | Planungslauf | ja |
| Datenobjekt | Preisdatenbank | relevante Datenbasis fuer Beschaffung | Navision / Preisdatenbank | Planungslauf | ja |
| Datenobjekt | Bedarfsspalten 0M bis 6M und Allzeitbedarf | Output fuer EK-001 | Planungslauf | Bestellvorschlag | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 | Planungslauf fehlgeschlagen | Nachtlauf laeuft nicht erfolgreich durch | Laufstatus kontrollieren, ERP-Verantwortlichen informieren, Ursache pruefen; in der Regel auf naechsten Nachtlauf warten | Ursache geprueft / naechster Nachtlauf erwartet |  | nein |
| ex2 | Bestandsabweichung erzeugt Eilbedarf | Bestand stimmt nicht mit realem Bestand ueberein | Bedarf entsteht nachtraeglich in Folgeprozessen | neuer oder dringender Bedarf sichtbar |  | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/MW-001-regeln.md`
- Regel-IDs: REG-MW-001-001, REG-MW-001-002

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Nachtlicher Planungslauf ist faellig | Materialwirtschaft |  | automatischer Startzeitpunkt |
| t1 | serviceTask | Planungslauf automatisch starten | Materialwirtschaft |  | Navision startet den Lauf |
| t2 | serviceTask | Eingabedaten auswerten | Materialwirtschaft |  | relevante ERP-Daten werden ausgewertet |
| t3 | businessRuleTask | Bedarf stueckgenau berechnen | Materialwirtschaft | REG-MW-001-001 | Detailberechnung bleibt Regelthema |
| gw1 | exclusiveGateway | Lauf erfolgreich? | Materialwirtschaft |  | Erfolg oder Stoerung des Nachtlaufs |
| t4 | serviceTask | Bedarfsspalten bereitstellen | Materialwirtschaft | REG-MW-001-002 | 0M bis 6M und Allzeitbedarf |
| t5 | sendTask | Bedarfsergebnis an EK-001 uebergeben | Materialwirtschaft |  | Grundlage fuer Bestellvorschlag |
| end_ok | endEvent | Bedarfsergebnis ist verfuegbar | Materialwirtschaft |  | Folgeprozess EK-001 kann starten |
| t6 | userTask | Laufstatus kontrollieren | Einkaufsleiter / Leiter Projektierung |  | Kontrolle ueber Meldung und ERP-Fenster |
| t7 | userTask | ERP-Verantwortlichen informieren | Einkaufsleiter / Leiter Projektierung |  | Stoerung wird intern eskaliert |
| t8 | manualTask | Stoerungsursache pruefen | ERP-Verantwortlicher |  | in der Regel laeuft es naechste Nacht wieder |
| end_error | endEvent | Ursache geprueft; naechster Nachtlauf erwartet | ERP-Verantwortlicher |  | technischer Klaerfall ohne manuellen Ersatzprozess |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | t3 |  |  |
| f4 | t3 | gw1 |  |  |
| f5 | gw1 | t4 | ja | Planungslauf ist erfolgreich durchgelaufen |
| f6 | t4 | t5 |  |  |
| f7 | t5 | end_ok |  |  |
| f8 | gw1 | t6 | nein | Planungslauf ist fehlgeschlagen oder nicht gelaufen |
| f9 | t6 | t7 |  |  |
| f10 | t7 | t8 |  |  |
| f11 | t8 | end_error |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-14
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-14 durch Import mit `bpmn-moddle`, 0 Warnungen
- Optikpruefung nach `$bpmn-optik-pruefer`: PDF/PNG-Lesedarstellung wurde am 2026-06-14 nach alter 8,0-Regel verbessert, Score 8.3/10. Nach neuer Projektregel ist dies keine Freigabe; erforderlich ist eine separate BPMN-DI-Layout-XML mit mindestens 9,5/10.
- Optikbericht: `reports/bpmn-optik/optikverbesserung-bestehende-diagramme-2026-06-14.md`
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-14
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/MW-001-planungslauf-durchfuehren-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung Layout-XML nach `$bpmn-optik-pruefer`: bestanden am 2026-06-14, Score 10.0/10; Pfeilanschluesse und No-Gap-Kontakt zu Ereigniskreisen geprueft
- Optikbericht 9,5: `reports/bpmn-optik/MW-001-planungslauf-durchfuehren-layout.no-gap.visual.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/MW-001-planungslauf-durchfuehren-layout.no-gap.svg`
- PDF aus XML erzeugt am: 2026-06-14
- PDF-Datei: `prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-aus-xml.pdf`
- Lesbare PDF-Datei: `prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-lesbar.pdf`
- Werkzeug / Import: `scripts/render_bpmn_xml_to_pdf.py`
- Import erfolgreich: technisch gerendert, fachliche Pruefung offen
- Zeichnung fachlich geprueft durch: offen
- BPMN-Tool-Konformitaet Layout-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 1 Diagramm.
- Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-2026-06-15.md`
- Offene Diagrammprobleme: Die statische DI-Pruefung meldet keine Layoutprobleme; das 9,5-Gate ist erreicht. Fachliche Pruefung der Zeichnung bleibt offen.

## Offene Fragen
- Welche Detailregeln nutzt die stueckgenaue Bedarfsberechnung?
- Welche Informationen aus der Preisdatenbank werden konkret im Planungslauf verwendet?
- Welche seltenen technischen Stoerungen loesen mehr aus als nur Ursachenpruefung und Warten auf den naechsten Nachtlauf?

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [ ] Definition fachlich vollstaendig validiert
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [ ] BPMN-Zeichnung importiert und geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
