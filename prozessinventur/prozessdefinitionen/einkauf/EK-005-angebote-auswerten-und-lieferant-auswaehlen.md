---
id: EK-005
abteilung: Einkauf
prozessname: "Angebote auswerten und Lieferant auswaehlen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-005-angebote-auswerten-lieferant-waehlen.md"
inventur_status: beschrieben
definition_status: fachlich_geprueft
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaeufer"
letzte_aktualisierung: 2026-06-15
---

# Angebote auswerten und Lieferant auswaehlen - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
Die Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.
Fuer BPMN sind hier nur die sichtbaren Entscheidungen und ihre Regelverweise dokumentiert.

## Interviewstand
- Status: fachlich aktualisiert und fuer BPMN-Mindestniveau erneut geprueft
- Letzte Interviewfrage: Welche Rolle spielt das Feld "Menge in Anfrage" bei EK-005?
- Naechste beste Frage: Nach welchen Kriterien entscheidet der Einkaeufer, ob auf fehlende Angebote gewartet oder angemahnt wird?
- Offene Muss-Fragen: keine zentrale Muss-Frage fuer BPMN-Mindestniveau; Detailkriterien Warten vs. Anmahnen gehoeren spaeter in die Regeldatenbank

## Kurzdefinition
- Zweck: Aus verfuegbaren Angeboten wird ein Lieferant oder eine Aufteilung auf mehrere Lieferanten festgelegt. Vor der eigentlichen Angebotsauswertung prueft der Einkaeufer ueber das Feld "Menge in Anfrage", ob noch Angebote fehlen.
- Startpunkt / Start-Event: Eine Position im Bestellvorschlag soll ausgewertet werden; das Feld "Menge in Anfrage" zeigt, ob noch offene Anfragemengen vorhanden sind.
- Endpunkt(e) / End-Event(s): Lieferant und Menge sind festgelegt; bei Splittung sind Lieferant/Menge je Teilmenge festgelegt.
- Ergebnis / fachlicher Output: Lieferantenentscheidung als Grundlage fuer EK-006 Bestellung erzeugen und ausloesen.
- In Scope: Feld "Menge in Anfrage" pruefen, Drilldown auf offene Anfragen oeffnen, fehlende Angebote je Lieferant bewerten, Warten oder Anmahnen entscheiden, Angebote pruefen, Systemvorschlag sichten, Preisauffaelligkeit bewerten, ggf. nachverhandeln, Ergebnis in Preisdatenbank eintragen, Lieferanten- oder Splittentscheidung treffen.
- Out of Scope: Anfrageerstellung, Angebotspreise erfassen/importieren, Bestellung erzeugen, Angebots-Anmahnung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Der Einkaeufer bearbeitet eine Bestellvorschlagsposition und prueft das Feld "Menge in Anfrage".
- Prozessgrenze Ende: EK-006 kann mit der Bestellung bzw. den Bestellungen starten.
- Vorprozess(e): EK-004 Anfragen erstellen und versenden; EK-015 Angebotspreise erfassen.
- Folgeprozess(e): EK-006 Bestellung erzeugen und ausloesen; bei fehlenden Angeboten EK-011 Angebots-Anmahnungen.
- Externe Pools / Partner: Lieferant bei Nachverhandlung.
- Nachrichtenfluesse: Nachverhandlungsanfrage oder -klaerung mit Lieferant per Mail oder muendlich.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Prueft offene Anfragen im Drilldown, bewertet fehlende Angebote, prueft Angebote, bewertet Abweichungen und entscheidet Lieferant bzw. Splittung | ja | Hauptrolle |
| Lieferant | Reagiert ggf. auf Nachverhandlung | nein | Externer Partner, nur bei Nachverhandlung sichtbar |
| Bestellvorschlag / Navision | Stellt Feld "Menge in Anfrage", Drilldown auf offene Anfragen, Angebotsdaten und Systemvorschlag bereit | nein | System/Datenbasis, keine eigene Lane in der Zeichnung noetig |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t0 | Feld "Menge in Anfrage" pruefen | Einkaeufer | Bestellvorschlagsposition, Feld "Menge in Anfrage" | offener Anfragebestand erkannt | REG-EK-005-001 | nein |
| t1 | Drilldown offene Anfragen pruefen | Einkaeufer | Feld "Menge in Anfrage", offene Anfragen | Lieferanten mit fehlenden Angeboten sind sichtbar | REG-EK-005-001 | nein |
| t1b | Angebote in Navision pruefen | Einkaeufer | importierte oder manuell erfasste Angebote, Preisdatenbank, Ergebnis der Drilldown-Pruefung | auswertbare Angebotsuebersicht | REG-EK-005-002 | nein |
| t2 | Systemvorschlag sichten | Einkaeufer | Systemvorschlag, Preis, Lieferzeit, VPE, MOQ, Staffelpreise | erste Auswahlgrundlage | REG-EK-005-002 | nein |
| t3 | Preisauffaelligkeit bewerten | Einkaeufer | Angebotsvergleich, Erwartung/Historie, Systemvorschlag | auffaelliger oder unauffaelliger Preis | REG-EK-005-003 | nein |
| t4 | Nachverhandlung fuehren | Einkaeufer | deutlich zu teurer Preis, Lieferantenkontakt | Nachverhandlungsergebnis | REG-EK-005-004 | nein |
| t5 | Nachverhandlungsergebnis eintragen | Einkaeufer | Nachverhandlungsergebnis | aktualisierte Preisdatenbank | REG-EK-005-005 | nein |
| t6 | Lieferantenentscheidung treffen | Einkaeufer | Angebotsdaten, Systemvorschlag, ggf. Nachverhandlungsergebnis | Lieferant oder Splittentscheidung | REG-EK-005-006 | nein |
| t7 | Split auf Teilmengen festlegen | Einkaeufer | Lieferantenentscheidung, Dringlichkeit, Lieferzeiten, Mengen | Menge je Lieferant | REG-EK-005-007 | nein |
| t8 | Entscheidung fuer Bestellung bereitstellen | Einkaeufer | Lieferant/Menge oder Teilmengen | Grundlage fuer EK-006 |  | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Fehlen relevante Angebote? | Einkaeufer | REG-EK-005-001 | ja -> Warten oder anmahnen pruefen; nein -> Angebote pruefen | nein |
| gw1b | Auf fehlende Angebote warten? | Einkaeufer | REG-EK-005-009 | ja -> Angebot bleibt offen; nein -> EK-011 Angebots-Anmahnung | ja |
| gw2 | Preis auffaellig teuer? | Einkaeufer | REG-EK-005-003 | ja -> Nachverhandlung pruefen/fuehren; nein -> Lieferantenentscheidung treffen | nein |
| gw3 | Nachverhandlung sinnvoll? | Einkaeufer | REG-EK-005-004 | ja -> Nachverhandlung fuehren; nein -> Lieferantenentscheidung treffen | nein |
| gw4 | Vom Systemvorschlag abweichen? | Einkaeufer | REG-EK-005-006 | ja -> manuelle Entscheidung; nein -> Systemvorschlag verwenden | nein |
| gw5 | Menge splitten? | Einkaeufer | REG-EK-005-007 | ja -> Split auf Teilmengen festlegen; nein -> ein Lieferant | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Bestellvorschlag / Angebotsauswertung | Sichtung von Feld "Menge in Anfrage", offenen Anfragen, Angeboten und Systemvorschlag | Navision | Einkaeufer | ja |
| Datenobjekt | Feld "Menge in Anfrage" | Zeigt offene Anfragemenge im Bestellvorschlag | EK-004 / Navision | EK-005 | ja |
| Datenobjekt | Drilldown offene Anfragen | Zeigt, fuer welche Lieferanten Angebote fehlen | Navision | Einkaeufer | ja |
| Datenobjekt | Preisdatenbank | Preise, Lieferzeiten, VPE, MOQ, Staffelpreise | EK-015 | EK-005 | ja |
| Datenobjekt | Systemvorschlag | Bester Preis mit rechtzeitiger Lieferzeit | Navision | Einkaeufer | ja |
| Datenobjekt | Zusatzbedingungen | Ungewoehnliche Angebotsbedingungen aus EK-015 | Mail / Angebotsbearbeitung | Einkaeufer | ja |
| Datenobjekt | Nachverhandlungsergebnis | Neuer Preis oder bestaetigte Kondition | Lieferant / Einkaeufer | Preisdatenbank | ja |
| Nachricht | Nachverhandlung mit Lieferant | Schriftliche oder muendliche Klaerung | Einkaeufer | Lieferant | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Systemvorschlag wird akzeptiert | Systemvorschlag fachlich passend | Entscheidung folgt Systemvorschlag | Lieferant festgelegt | REG-EK-005-006 | nein |
| var2 | Abweichung vom Systemvorschlag | Einkaeufer entscheidet manuell anders | Abweichung wird nicht separat dokumentiert | Lieferant manuell festgelegt | REG-EK-005-006 | nein |
| var3 | Splitentscheidung | Menge soll auf mehrere Lieferanten verteilt werden | Teilmengen je Lieferant festlegen | zwei Bestellungen in EK-006 | REG-EK-005-007 | nein |
| ex1 | Relevantes Angebot fehlt | Drilldown zeigt fehlendes Angebot eines Lieferanten | Einkaeufer entscheidet Warten oder Anmahnen | Angebot bleibt offen oder EK-011 wird erforderlich | REG-EK-005-001, REG-EK-005-009 | ja |
| ex2 | Preis deutlich zu teuer | Preis faellt in Auswertung auf | ggf. Nachverhandlung; Ergebnis in Preisdatenbank eintragen | korrigierte Entscheidungsgrundlage | REG-EK-005-003, REG-EK-005-004, REG-EK-005-005 | nein |
| ex3 | Fehlerhafter Preis zugunsten Boening | Preisfehler wird nicht erkannt | Lieferant meldet sich vermutlich spaeter | Risiko bleibt ausserhalb EK-005 | REG-EK-005-008 | nein |
| ex4 | Fehlerhafter Preis zulasten Boening | Preisfehler bleibt unentdeckt | ggf. keine Korrektur | Risiko bleibt bestehen | REG-EK-005-008 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-005-regeln.md`
- Regel-IDs: REG-EK-005-001, REG-EK-005-002, REG-EK-005-003, REG-EK-005-004, REG-EK-005-005, REG-EK-005-006, REG-EK-005-007, REG-EK-005-008, REG-EK-005-009

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Bestellvorschlagsposition auswerten | Einkaeufer | REG-EK-005-001 | Feld "Menge in Anfrage" ist sichtbar |
| t0 | userTask | Feld Menge in Anfrage pruefen | Einkaeufer | REG-EK-005-001 | offene Anfragemenge im Bestellvorschlag pruefen |
| t1 | userTask | Drilldown offene Anfragen pruefen | Einkaeufer | REG-EK-005-001 | Lieferanten mit fehlenden Angeboten erkennen |
| gw1 | exclusiveGateway | Fehlen relevante Angebote? | Einkaeufer | REG-EK-005-001 | fehlende Lieferantenangebote bewerten |
| gw1b | exclusiveGateway | Auf fehlende Angebote warten? | Einkaeufer | REG-EK-005-009 | Ermessensentscheidung Warten oder Anmahnen |
| t1b | userTask | Angebote in Navision pruefen | Einkaeufer | REG-EK-005-002 | Angebote und Preisdatenbank sichten |
| t2 | userTask | Systemvorschlag sichten | Einkaeufer | REG-EK-005-002 | bester Preis mit rechtzeitiger Lieferzeit |
| t3 | userTask | Preisauffaelligkeit bewerten | Einkaeufer | REG-EK-005-003 | deutlich teure Preise erkennen |
| gw2 | exclusiveGateway | Preis auffaellig teuer? | Einkaeufer | REG-EK-005-003 | entscheidet ueber moegliche Nachverhandlung |
| gw3 | exclusiveGateway | Nachverhandlung sinnvoll? | Einkaeufer | REG-EK-005-004 | Ermessensentscheidung des Einkaeufers |
| t4 | userTask | Nachverhandlung fuehren | Einkaeufer | REG-EK-005-004 | schriftlich oder muendlich mit Lieferant |
| t5 | userTask | Nachverhandlungsergebnis eintragen | Einkaeufer | REG-EK-005-005 | Ergebnis in Preisdatenbank erfassen |
| gw4 | exclusiveGateway | Vom Systemvorschlag abweichen? | Einkaeufer | REG-EK-005-006 | Systemvorschlag akzeptieren oder manuell abweichen |
| t6 | userTask | Lieferantenentscheidung treffen | Einkaeufer | REG-EK-005-006 | Lieferant fachlich festlegen |
| gw5 | exclusiveGateway | Menge splitten? | Einkaeufer | REG-EK-005-007 | ein Lieferant oder mehrere Lieferanten |
| t7 | userTask | Split auf Teilmengen festlegen | Einkaeufer | REG-EK-005-007 | Menge je Lieferant festlegen |
| t8 | sendTask | Entscheidung fuer Bestellung bereitstellen | Einkaeufer |  | Uebergabe an EK-006 |
| end_ok | endEvent | Lieferant und Menge festgelegt | Einkaeufer |  | EK-006 kann starten |
| end_wait | endEvent | Auf Angebot warten | Einkaeufer | REG-EK-005-009 | Angebot bleibt offen |
| end_reminder | endEvent | Angebots-Anmahnung erforderlich | Einkaeufer | REG-EK-005-009 | Folgeprozess EK-011 |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t0 |  |  |
| f2 | t0 | t1 |  |  |
| f3 | t1 | gw1 |  |  |
| f4 | gw1 | gw1b | ja | relevante Angebote fehlen noch |
| f5 | gw1 | t1b | nein | keine relevanten Angebote fehlen bzw. ausreichende Angebote liegen vor |
| f5a | gw1b | end_wait | ja | auf fehlendes Angebot warten |
| f5b | gw1b | end_reminder | nein | fehlendes Angebot anmahnen |
| f5c | t1b | t2 |  |  |
| f5d | t2 | t3 |  |  |
| f6 | t3 | gw2 |  |  |
| f7 | gw2 | gw4 | nein | Preis nicht auffaellig teuer |
| f8 | gw2 | gw3 | ja | Preis auffaellig teuer |
| f9 | gw3 | t4 | ja | Nachverhandlung sinnvoll |
| f10 | gw3 | gw4 | nein | keine Nachverhandlung |
| f11 | t4 | t5 |  |  |
| f12 | t5 | gw4 |  |  |
| f13 | gw4 | t6 | nein | Systemvorschlag wird verwendet |
| f14 | gw4 | t6 | ja | manuelle Abweichung vom Systemvorschlag |
| f15 | t6 | gw5 |  |  |
| f16 | gw5 | t8 | nein | ein Lieferant |
| f17 | gw5 | t7 | ja | Menge wird geteilt |
| f18 | t7 | t8 |  |  |
| f19 | t8 | end_ok |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-15; nach fachlicher Klaerung "Menge in Anfrage" neu erzeugt am 2026-06-15
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Datei: `prozessinventur/bpmn/xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen.bpmn`
- XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 0 Diagramme
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-15
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-15 nach fachlicher Aktualisierung, Score 9.6/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.visual.md`
- Optik-Abschlussbericht: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.abschluss.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.svg`
- Werkzeug / Import: `bpmn-moddle`
- Import erfolgreich: ja; Modell-XML 0 Warnungen, 1 Prozess, 0 Diagramme; Layout-XML 0 Warnungen, 1 Prozess, 1 Diagramm
- Zeichnung fachlich geprueft durch: offen
- Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-beschreibung.pdf`
- Offene Diagrammprobleme: Nur Warnung `large_canvas`; 9,5-Gate ist erreicht.

## Offene Fragen
- Konkretes Beispiel fuer Validierung noch offen.
- Kriterien fuer Warten vs. Anmahnen bei fehlenden Angeboten im Drilldown sind noch zu vertiefen.
- Detailregeln zu Preisauffaelligkeit, Lieferantentreue, Qualitaetserfahrung, Lieferrisiko und Dringlichkeit werden spaeter in der Regeldatenbank ausgearbeitet.
- Keine zentrale offene Muss-Frage fuer BPMN-Mindestniveau bekannt. Detailkriterien fuer Warten vs. Anmahnen werden spaeter in der Regeldatenbank ausgearbeitet.

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-15; nachtraegliche fachliche Aenderung am 2026-06-15 eingearbeitet und erneut geprueft
- Ergebnis Prozess-Gate: bestanden fuer Arbeitsstand EK-005 mit Feld "Menge in Anfrage"
- Ergebnis Regel-Gate: bestanden fuer entscheidungsrelevante EK-005-Regeln auf Mindestniveau
- Begruendung: Start, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen, Folgeprozesse und sichtbare Entscheidungen sind ausreichend beschrieben.
- Einschraenkung: Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer Arbeitsstand bestaetigt
- [x] Regeln je Entscheidung ausreichend erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML nach fachlicher Aenderung neu erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
- [x] Beschreibungs-PDF nach neuer Zeichnung neu erzeugt
