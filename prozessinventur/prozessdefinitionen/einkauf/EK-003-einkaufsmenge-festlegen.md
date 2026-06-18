---
id: EK-003
abteilung: Einkauf
prozessname: "Einkaufsmenge festlegen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-003-einkaufsmenge-festlegen.md"
inventur_status: beschrieben
definition_status: vorlaeufig_definiert
regel_status: vorlaeufig_angelegt
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaeufer"
letzte_aktualisierung: 2026-06-14
---

# Einkaufsmenge festlegen - Prozessdefinition

## Hinweis
Diese Datei ist ein vorlaeufiger BPMN-faehiger Arbeitsstand aus der Inventurquelle.
Sie dient dazu, EK-003 als anzeigeunabhaengige BPMN-Modell-XML und als separate Lesedarstellung zu erzeugen.
Die fachliche Validierung am konkreten Beispiel steht noch aus.

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Letzte Interviewfrage: Wie wird aus der vorgeschlagenen Bedarfsmenge die tatsaechliche Einkaufsmenge?
- Naechste beste Frage: Gibt es eine explizite Regel, wann Mengen auf mehrere Liefertermine aufgeteilt werden?
- Offene Muss-Fragen: Terminaufteilungsregel, Umgang mit fehlender Preiszeile, fachliche Pruefung der BPMN-Zeichnung

## Kurzdefinition
- Zweck: Fuer jede zugewiesene Bedarfsposition wird die tatsaechlich anzufragende oder zu bestellende Einkaufsmenge festgelegt.
- Startpunkt / Start-Event: Dem Einkaeufer liegt eine zugewiesene Bedarfsposition aus EK-002 vor.
- Endpunkt(e) / End-Event(s): Einkaufsmenge ist festgelegt; optional ist eine Terminaufteilung vorbereitet.
- Ergebnis / fachlicher Output: Festgelegte Einkaufsmenge je Position als Grundlage fuer EK-004.
- In Scope: Mengenpruefung, Abgleich mit VPE, MOQ, Preiszeilen und Verbrauchshistorik, manuelle Mengenanpassung, optionale Terminaufteilung.
- Out of Scope: Lieferantenauswahl, Angebotsauswertung, Preisverhandlung, Bestellausloesung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Bearbeitungspaket aus EK-002 liegt beim Einkaeufer vor.
- Prozessgrenze Ende: Position ist mengenmaessig fuer Anfrage oder weitere Einkaufsbearbeitung vorbereitet.
- Vorprozess(e): EK-002 Bedarfe verteilen.
- Folgeprozess(e): EK-004 Anfragen erstellen und versenden.
- Externe Pools / Partner: keine.
- Nachrichtenfluesse: keine externen Nachrichtenfluesse.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Prueft Bedarf, Stammdaten und Historik; legt Einkaufsmenge fest | ja | Hauptbearbeiter |
| Einkaufsleiter | Unterstuetzt bei Unsicherheit oder Abweichung | nein | Eskalations-/Rueckfragefall |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Bedarfsposition pruefen | Einkaeufer | zugewiesene Bestellvorschlagsposition mit 6M-Bedarf | gepruefte Ausgangsmenge |  | nein |
| t2 | VPE MOQ und Preiszeilen pruefen | Einkaeufer | Preiszeilen je Beschaffungsalternative | relevante Mengenparameter | REG-EK-003-001, REG-EK-003-002 | nein |
| t3 | Verbrauchshistorik beruecksichtigen | Einkaeufer | Verbrauchshistorik, Erfahrungswissen | Einschaetzung zur sinnvollen Menge | REG-EK-003-003 | nein |
| t4 | Einkaufsmenge festlegen | Einkaeufer | Ausgangsmenge, VPE, MOQ, Historik | festgelegte Einkaufsmenge | REG-EK-003-001, REG-EK-003-002, REG-EK-003-003 | nein |
| t5 | Menge manuell anpassen | Einkaeufer | Abweichungsbedarf | angepasste Einkaufsmenge | REG-EK-003-004 | nein |
| t6 | Terminaufteilung vorbereiten | Einkaeufer | festgelegte Menge, Terminbedarf | Menge auf mehrere Liefertermine verteilt | REG-EK-003-005 | ja |
| t7 | Unsicherheit mit Einkaufsleiter klaeren | Einkaufsleiter | unklare Mengenentscheidung | Entscheidungshinweis oder Freigabe zur Weiterbearbeitung | REG-EK-003-006 | ja |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Muss die Menge wegen VPE MOQ Historik oder Preisstaffel angepasst werden? | Einkaeufer | REG-EK-003-001, REG-EK-003-002, REG-EK-003-003, REG-EK-003-004 | ja -> Menge manuell anpassen; nein -> Einkaufsmenge festgelegt | nein |
| gw2 | Soll die Menge auf mehrere Liefertermine verteilt werden? | Einkaeufer | REG-EK-003-005 | ja -> Terminaufteilung vorbereiten; nein -> Mengenfestlegung abschliessen | ja |
| gw3 | Besteht Unsicherheit oder Abweichung? | Einkaeufer | REG-EK-003-006 | ja -> mit Einkaufsleiter klaeren; nein -> Mengenfestlegung abschliessen | ja |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Bestellvorschlag | Anzeige und Bearbeitung der Bedarfsposition | EK-002 / Navision | Einkaeufer | ja |
| System | Preiszeilen-Tabelle | Quelle fuer VPE, MOQ und Staffelpreise | Navision | Einkaeufer | ja |
| Datenobjekt | Bestellvorschlagsposition | Ausgangsbedarf mit voreingestellter Menge | EK-002 | EK-003 | ja |
| Datenobjekt | VPE | Verpackungseinheit je Beschaffungsalternative | Preiszeile | EK-003 | ja |
| Datenobjekt | MOQ | Mindestbestellmenge je Beschaffungsalternative | Preiszeile | EK-003 | ja |
| Datenobjekt | Verbrauchshistorik | Plausibilisierung und Ermessensgrundlage | Navision / Erfahrungswissen | Einkaeufer | ja |
| Datenobjekt | Festgelegte Einkaufsmenge | Output fuer Anfrage oder weitere Bearbeitung | EK-003 | EK-004 | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Normalfall ohne Anpassung | vorgeschlagene Menge ist plausibel und passt zu Mengenparametern | Menge wird uebernommen | Einkaufsmenge festgelegt | REG-EK-003-004 | nein |
| var2 | Mengenanpassung | VPE, MOQ, Preisstaffel oder Historik sprechen fuer abweichende Menge | Einkaeufer passt Menge manuell an | angepasste Einkaufsmenge festgelegt | REG-EK-003-001, REG-EK-003-002, REG-EK-003-003, REG-EK-003-004 | nein |
| var3 | Aufteilung auf mehrere Liefertermine | Menge soll nicht in einer Lieferung kommen | Einkaeufer bereitet Terminaufteilung vor | Menge mit Lieferterminaufteilung vorbereitet | REG-EK-003-005 | ja |
| ex1 | Preiszeile fehlt oder unvollstaendig | VPE, MOQ oder Preiszeile nicht gepflegt | weitere Klaerung noetig; konkreter Ablauf offen | Mengenentscheidung vorlaeufig offen oder mit Erfahrungswert getroffen | REG-EK-003-007 | ja |
| ex2 | Unsicherheit oder Abweichung | Einkaeufer ist unsicher | Rueckfrage beim Einkaufsleiter | Entscheidung kann fortgesetzt werden | REG-EK-003-006 | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-003-regeln.md`
- Regel-IDs: REG-EK-003-001, REG-EK-003-002, REG-EK-003-003, REG-EK-003-004, REG-EK-003-005, REG-EK-003-006, REG-EK-003-007

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Bedarfsposition ist zugewiesen | Einkaeufer |  | Folge aus EK-002 |
| t1 | userTask | Bedarfsposition pruefen | Einkaeufer |  | 6M-Bedarf und Position pruefen |
| t2 | userTask | VPE MOQ und Preiszeilen pruefen | Einkaeufer | REG-EK-003-001, REG-EK-003-002 | Mengenparameter aus Preiszeilen |
| t3 | userTask | Verbrauchshistorik beruecksichtigen | Einkaeufer | REG-EK-003-003 | Historik und Erfahrungswissen |
| gw1 | exclusiveGateway | Mengenanpassung erforderlich? | Einkaeufer | REG-EK-003-001, REG-EK-003-002, REG-EK-003-003, REG-EK-003-004 | Entscheidung zur manuellen Anpassung |
| t4 | businessRuleTask | Einkaufsmenge festlegen | Einkaeufer | REG-EK-003-001, REG-EK-003-002, REG-EK-003-003 | Zielmenge festlegen |
| t5 | manualTask | Menge manuell anpassen | Einkaeufer | REG-EK-003-004 | Anpassung wegen VPE MOQ Historik oder Staffel |
| gw2 | exclusiveGateway | Terminaufteilung noetig? | Einkaeufer | REG-EK-003-005 | optionale Aufteilung |
| t6 | manualTask | Terminaufteilung vorbereiten | Einkaeufer | REG-EK-003-005 | mehrere Liefertermine vorbereiten |
| gw3 | exclusiveGateway | Unsicherheit oder Abweichung? | Einkaeufer | REG-EK-003-006 | Rueckfragefall |
| t7 | userTask | Unsicherheit mit Einkaufsleiter klaeren | Einkaufsleiter | REG-EK-003-006 | Klaerung bei Abweichung |
| end_ok | endEvent | Einkaufsmenge ist festgelegt | Einkaeufer |  | Folgeprozess EK-004 |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | t3 |  |  |
| f4 | t3 | gw1 |  |  |
| f5 | gw1 | t5 | ja | Menge muss angepasst werden |
| f6 | t5 | t4 |  |  |
| f7 | gw1 | t4 | nein | vorgeschlagene Menge ist plausibel |
| f8 | t4 | gw2 |  |  |
| f9 | gw2 | t6 | ja | Aufteilung auf mehrere Liefertermine |
| f10 | t6 | gw3 |  |  |
| f11 | gw2 | gw3 | nein | keine Terminaufteilung |
| f12 | gw3 | t7 | ja | Unsicherheit oder Abweichung |
| f13 | t7 | end_ok |  |  |
| f14 | gw3 | end_ok | nein | Mengenentscheidung abgeschlossen |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-14
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-14 durch Import mit `bpmn-moddle`, 0 Warnungen
- Optikpruefung nach `$bpmn-optik-pruefer`: PDF/PNG-Lesedarstellung wurde am 2026-06-14 nach alter 8,0-Regel verbessert, Score 8.2/10. Nach neuer Projektregel ist dies keine Freigabe; erforderlich ist eine separate BPMN-DI-Layout-XML mit mindestens 9,5/10.
- Optikbericht: `reports/bpmn-optik/optikverbesserung-bestehende-diagramme-2026-06-14.md`
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-14
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-003-einkaufsmenge-festlegen-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung Layout-XML nach `$bpmn-optik-pruefer`: bestanden am 2026-06-14, Score 9.6/10; Pfeilanschluesse und No-Gap-Kontakt zu Ereigniskreisen geprueft
- Optikbericht 9,5: `reports/bpmn-optik/EK-003-einkaufsmenge-festlegen-layout.no-gap.visual.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-003-einkaufsmenge-festlegen-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-003-einkaufsmenge-festlegen-layout.no-gap.svg`
- PDF aus XML erzeugt am: 2026-06-14
- Lesbare PDF-Datei: `prozessinventur/bpmn/zeichnungen/einkauf/EK-003-einkaufsmenge-festlegen-lesbar.pdf`
- Werkzeug / Import: `scripts/render_ek003_xml_clean_pdf.py`
- Import erfolgreich: technisch gerendert, fachliche Pruefung offen
- Zeichnung fachlich geprueft durch: offen
- BPMN-Tool-Konformitaet Layout-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 1 Diagramm.
- Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-2026-06-15.md`
- Offene Diagrammprobleme: Die statische DI-Pruefung meldet nur eine Breitenwarnung `large_canvas`; das 9,5-Gate ist erreicht. Terminaufteilung, fehlende Preiszeile und Rueckfragefall muessen fachlich noch geprueft werden.

## Offene Fragen
- Gibt es eine explizite Regel, wann auf mehrere Liefertermine aufgeteilt wird?
- Was passiert, wenn fuer eine Lieferantenzeile noch keine Preiszeile gepflegt ist?
- Was passiert, wenn VPE oder MOQ fehlen oder offensichtlich falsch sind?
- Wann wird der Einkaufsleiter tatsaechlich einbezogen?
- Ist die Terminaufteilung Teil von EK-003 oder erst Teil der spaeteren Bestellung?

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [ ] Definition fachlich ausreichend fuer Arbeitsstand bestaetigt
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [ ] BPMN-Zeichnung fachlich fuer Arbeitsstand geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
