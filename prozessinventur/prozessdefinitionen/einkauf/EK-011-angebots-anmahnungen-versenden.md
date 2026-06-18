---
id: EK-011
abteilung: Einkauf
prozessname: "Angebots-Anmahnungen versenden"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-011-angebots-anmahnungen.md"
inventur_status: beschrieben
definition_status: ausreichend_fuer_bpmn_gate
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_bestanden
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-16
---

# Angebots-Anmahnungen versenden - Prozessdefinition

## Hinweis
Diese Datei ist ein fachlich vorgefuellter Arbeitsstand fuer das Prozessdefinitionsinterview.
Sie ist fachlich ausreichend fuer das BPMN-Gate; Detailregeln wie der genaue Schwellwert fuer "dauerhaft" bleiben spaeterer Regeldokumentation vorbehalten.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-011-angebots-anmahnungen.md`.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Letzte Interviewfrage: Wann und durch wen werden Angebots-Anmahnungen ausgeloest und welche Alternativen gibt es?
- Ergebnis: Anmahnung fruehestens 5 bis 7 Tage nach Anfrageversand; nur wenn noch nicht eingekauft wurde; Ausfuehrung priorisiert durch Kollegin 3, danach durch die Person, die die Anfrage versendet hat, danach durch einen anderen Einkaeufer; Alternativen Telefonat, manuelle Mail oder erneuter Versand der urspruenglichen Anfrage ueber Sendehaken-Mechanismus. Fachlich abgeschlossen ist der Prozess, wenn das Angebot eingetragen wurde, das Teil bestellt ist und damit kein Angebot mehr notwendig ist, oder wenn der Lieferant dauerhaft nicht anbietet und die Lieferantensperre an EK-022 uebergeben wird. Die Sperrentscheidung trifft der Einkauf alleine; konkret einer der Einkaeufer.
- Naechste beste Frage: Konkreten Referenzfall fuer Angebots-Anmahnung spaeter validieren.
- Offene Muss-Fragen: keine fuer BPMN; der genaue Schwellwert fuer "dauerhaft" bleibt Detailregel.

## Kurzdefinition
- Zweck: Fehlende Angebotsantworten werden nachgehalten, damit Beschaffung oder Angebotsauswertung nicht unnoetig blockiert bleibt.
- Startpunkt / Start-Event: Eine Anfrage ist seit fruehestens 5 bis 7 Tagen nach Anfrageversand ohne Angebot offen.
- Endpunkt(e) / End-Event(s): Angebot wurde eingetragen; oder Teil wurde bestellt und dadurch ist kein Angebot mehr notwendig; oder Lieferantensperre wurde an EK-022 uebergeben.
- Ergebnis / fachlicher Output: Angebotsklaerung ist abgeschlossen, weil entweder ein Angebot vorliegt, die Beschaffung ohne weiteres Angebot erfolgt ist oder ein dauerhaft nicht anbietender Lieferant zur Sperre uebergeben wurde.
- In Scope: Pruefung offener Angebote, Entscheidung ob Anmahnung noch sinnvoll ist, Wahl der Anmahnart, Durchfuehrung der Anmahnung und Nachhalten bis Angebot eingetragen oder Teil bestellt ist.
- Out of Scope: Erstversand der Anfrage (EK-004), Angebotserfassung (EK-015), Angebotsauswertung und Lieferantenauswahl (EK-005), Bestellung (EK-006).

## BPMN-Abgrenzung
- Prozessgrenze Start: Offene Anfrage ohne Angebotsantwort erreicht die frueheste Anmahnschwelle von 5 bis 7 Tagen nach Anfrageversand.
- Prozessgrenze Ende: Angebot ist eingetragen, Teil ist bestellt und damit ist kein Angebot mehr notwendig, oder die Lieferantensperre ist an EK-022 uebergeben.
- Vorprozess(e): EK-004 Anfragen erstellen und versenden.
- Folgeprozess(e): EK-015 Angebotspreise erfassen; EK-005 Angebote auswerten und Lieferant auswaehlen; EK-022 Lieferantensperre ueber Kreditorenkarte bei dauerhaft ausbleibender Angebotsabgabe; ggf. Einkauf bei anderem Lieferanten.
- Externe Pools / Partner: Lieferant als Nachrichtenempfaenger.
- Nachrichtenfluesse: Telefonat, manuelle Mail oder erneuter Versand der Anfrage an Lieferanten.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkauf | Offene Anfragen pruefen, Anmahnentscheidung treffen und Anmahnung ausfuehren | ja | eine gemeinsame Lane; Ausfuehrungsprioritaet: Kollegin 3, dann versendender Einkaeufer, dann anderer Einkaeufer |
| Lieferant | Angebot liefern oder auf Anmahnung reagieren | nein | externer Partner; in BPMN ggf. nicht als Lane, sondern als Nachrichtenempfaenger darstellen |
| Navision / Anfrage-Routine | Erneuten Versand der Anfragen ohne Sendehaken ausfuehren | nein | Systemfunktion, nicht fachlicher Entscheider |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Offene Anfrage ohne Angebot erkennen | Einkauf | offene Anfrage, Anfragedatum, Angebotsstatus | anmahnbare Anfrage erkannt | REG-EK-011-001 | nein |
| t2 | Pruefen ob Anmahnschwelle erreicht ist | Einkauf | Anfragedatum | Entscheidung, ob fruehestens 5 bis 7 Tage vergangen sind | REG-EK-011-001 | nein |
| t3 | Pruefen ob bereits eingekauft wurde | Einkauf | Anfragestatus, Beschaffungsstand | Entscheidung, ob Anmahnung noch erforderlich ist | REG-EK-011-002 | nein |
| t4 | Anmahnart und ausfuehrende Person festlegen | Einkauf | offene Anfrage, Rollenprioritaet, interne Arbeitsverteilung | gewaehlt: ausfuehrende Person nach Prioritaet sowie Telefonat, manuelle Mail oder erneuter Anfrageversand | REG-EK-011-003, REG-EK-011-004 | nein |
| t5 | Telefonisch anmahnen | Einkauf | Lieferant, Anfrage | Lieferant telefonisch erinnert | REG-EK-011-004 | nein |
| t6 | Manuelle Mail verfassen | Einkauf | Lieferant, Anfrage | manuelle Anmahnmail versendet | REG-EK-011-004 | nein |
| t7 | Sendehaken entfernen | Einkauf | urspruengliche Anfrage in Navision | Anfrage steht fuer erneuten Versand bereit | REG-EK-011-005 | nein |
| t8 | Versandfunktion fuer Anfragen ohne Sendehaken aufrufen | Navision / Anfrage-Routine | Anfragen ohne Sendehaken | urspruengliche Anfrage erneut versendet | REG-EK-011-005 | nein |
| t9 | Angebots- oder Beschaffungsstatus nachhalten | Einkauf | angemahnte Anfrage, Lieferantenreaktion, Beschaffungsstand | Entscheidung, ob Angebot eingetragen, Teil bestellt oder Lieferantensperre erforderlich ist | REG-EK-011-006, REG-EK-011-007 | nein |
| t10 | Lieferantensperre an EK-022 uebergeben | Einkauf | Lieferantenreaktion, dauerhaft fehlendes Angebot, Kreditorenkarte | Einer der Einkaeufer entscheidet die Sperre und stoesst die Lieferantensperre im Lieferantenstamm an | REG-EK-011-006 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Ist die Anmahnschwelle erreicht? | Einkauf | REG-EK-011-001 | ja -> Einkauf bereits erfolgt pruefen; nein -> noch keine Anmahnung | nein |
| gw2 | Wurde bereits eingekauft? | Einkauf | REG-EK-011-002 | ja -> keine Anmahnung; nein -> Anmahnart festlegen | nein |
| gw3 | Welche Anmahnart wird gewaehlt? | Einkauf | REG-EK-011-004 | Telefonat; manuelle Mail; erneuter Anfrageversand | nein |
| gw4 | Ist der Vorgang abgeschlossen? | Einkauf | REG-EK-011-006, REG-EK-011-007 | Angebot eingetragen; Teil bestellt; dauerhaft kein Angebot -> Lieferantensperre | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Anfragemaske | Anfragestatus, Sendehaken und erneuter Versand | Navision | Einkauf | ja |
| Feld | Sendehaken | Steuert erneuten Versand der urspruenglichen Anfrage | Navision Anfrage | Navision Anfrage-Routine | ja |
| Datenobjekt | offene Anfrage | Grundlage fuer Anmahnung | EK-004 | Einkauf | ja |
| Nachricht | manuelle Mail / erneute Anfrage | Erinnerung an Lieferant | Einkauf / Navision | Lieferant | ja |
| Datenobjekt | Kreditorenkarte / Feld "Sperre" | Umsetzung der Lieferantensperre im Folgeprozess EK-022 | Navision Lieferantenstamm | Einkauf / FIBU | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 | Anmahnschwelle noch nicht erreicht | Anfrage juenger als 5 bis 7 Tage | keine Anmahnung | Anfrage bleibt offen | REG-EK-011-001 | nein |
| ex2 | Es wurde bereits eingekauft | Beschaffung ist ohne das fehlende Angebot erfolgt | keine Anmahnung | Vorgang endet ohne Anmahnung | REG-EK-011-002 | nein |
| ex3 | Telefonische Anmahnung | Anmahnart Telefonat gewaehlt | Lieferant wird angerufen | Lieferant erinnert | REG-EK-011-004 | nein |
| ex4 | Manuelle Mail | Anmahnart manuelle Mail gewaehlt | Mail wird frei formuliert und versendet | Lieferant erinnert | REG-EK-011-004 | nein |
| ex5 | Erneuter Versand der urspruenglichen Anfrage | Anmahnart erneuter Versand gewaehlt | Sendehaken entfernen und Versandfunktion fuer alle Anfragen ohne Sendehaken aufrufen | Anfrage erneut versendet | REG-EK-011-005 | nein |
| ex6 | Lieferant bietet dauerhaft nicht an | auch nach Anmahnung kein Angebot | Einer der Einkaeufer entscheidet die Sperre; Lieferant wird gesperrt; bei Bedarf wird bei anderem Lieferanten gekauft | Lieferantensperre an EK-022 uebergeben | REG-EK-011-006 | nein |
| ex7 | Angebot wird eingetragen | Lieferant sendet Angebot | Angebot wird in EK-015 eingetragen | Prozess abgeschlossen | REG-EK-011-007 | nein |
| ex8 | Teil wird bestellt | Beschaffung erfolgt ohne weiteres Angebot | Teil wird bestellt; Angebot wird nicht mehr benoetigt | Prozess abgeschlossen | REG-EK-011-007 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-011-regeln.md`
- Regel-IDs: REG-EK-011-001, REG-EK-011-002, REG-EK-011-003, REG-EK-011-004, REG-EK-011-005, REG-EK-011-006, REG-EK-011-007

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Offene Anfrage ohne Angebot erreicht Anmahnschwelle | Einkauf | REG-EK-011-001 | Fruehestens 5 bis 7 Tage nach Anfrageversand ist noch kein Angebot vorhanden |
| t1 | userTask | Offene Anfrage pruefen | Einkauf | REG-EK-011-001 | Einkauf prueft offene Anfrage und Angebotsstatus |
| gw1 | exclusiveGateway | Anmahnschwelle erreicht? | Einkauf | REG-EK-011-001 | Entscheidung, ob Anmahnung zeitlich schon zulaessig ist |
| end_wait | endEvent | Noch keine Anmahnung | Einkauf | REG-EK-011-001 | Anfrage bleibt offen, weil 5 bis 7 Tage noch nicht erreicht sind |
| t2 | userTask | Beschaffungsstand pruefen | Einkauf | REG-EK-011-002 | Einkauf prueft, ob bereits eingekauft wurde |
| gw2 | exclusiveGateway | Bereits eingekauft? | Einkauf | REG-EK-011-002 | Nur nicht eingekaufte Anfragen werden angemahnt |
| end_ordered_before | endEvent | Bereits bestellt | Einkauf | REG-EK-011-002, REG-EK-011-007 | Vorgang endet, weil das Teil bereits bestellt ist und kein Angebot mehr notwendig ist |
| t3 | userTask | Anmahnart festlegen | Einkauf | REG-EK-011-003, REG-EK-011-004 | Einkauf legt Ausfuehrenden nach Prioritaet fest und waehlt den Anmahnkanal |
| gw3 | exclusiveGateway | Welche Anmahnart? | Einkauf | REG-EK-011-004 | Auswahl Telefon, manuelle Mail oder erneuter Anfrageversand |
| t4 | userTask | Telefonisch anmahnen | Einkauf | REG-EK-011-004 | Lieferant wird angerufen |
| t5 | userTask | Manuelle Mail senden | Einkauf | REG-EK-011-004 | Lieferant erhaelt frei formulierte Anmahnmail |
| t6 | userTask | Sendehaken entfernen | Einkauf | REG-EK-011-005 | Urspruengliche Anfrage wird fuer erneuten Versand markiert |
| t7 | serviceTask | Anfragen ohne Sendehaken versenden | Navision / Anfrage-Routine | REG-EK-011-005 | Navision-Funktion versendet alle Anfragen ohne Sendehaken |
| t8 | userTask | Status nachhalten | Einkauf | REG-EK-011-006, REG-EK-011-007 | Einkauf haelt nach, ob Angebot eingeht, das Teil bestellt wird oder der Lieferant dauerhaft nicht anbietet |
| gw4 | exclusiveGateway | Angebot eingetragen, Teil bestellt oder dauerhaft kein Angebot? | Einkauf | REG-EK-011-006, REG-EK-011-007 | Entscheidung ueber fachliches Prozessende oder Lieferantensperre |
| end_offer | endEvent | Angebot eingetragen | Einkauf | REG-EK-011-007 | Prozess endet mit eingetragenem Angebot |
| end_ordered | endEvent | Teil bestellt | Einkauf | REG-EK-011-007 | Prozess endet, weil kein Angebot mehr notwendig ist |
| t10 | userTask | Lieferantensperre an EK-022 uebergeben | Einkauf | REG-EK-011-006 | Einer der Einkaeufer entscheidet die Sperre und stoesst die Sperrpflege im Lieferantenstamm an |
| end_supplier_block | endEvent | Lieferantensperre an EK-022 uebergeben | Einkauf | REG-EK-011-006 | Prozess endet mit sichtbarer Uebergabe zur Lieferantensperre / Kreditorenkarte |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 | Start | offene Anfrage ist anmahnberechtigt zu pruefen |
| f2 | t1 | gw1 | Anfrage geprueft | Angebotsstatus bekannt |
| f3 | gw1 | end_wait | nein | Anmahnschwelle noch nicht erreicht |
| f4 | gw1 | t2 | ja | fruehestens 5 bis 7 Tage vergangen |
| f5 | t2 | gw2 | Beschaffungsstand bekannt | Einkaufstatus geprueft |
| f6 | gw2 | end_ordered_before | ja | es wurde bereits eingekauft |
| f7 | gw2 | t3 | nein | noch nicht eingekauft |
| f8 | t3 | gw3 | Anmahnart festgelegt | Kanal gewaehlt |
| f9 | gw3 | t4 | Telefonat | telefonisch anmahnen |
| f10 | t4 | t8 | erledigt | Lieferant angerufen |
| f11 | gw3 | t5 | manuelle Mail | Mail verfassen |
| f12 | t5 | t8 | erledigt | Mail versendet |
| f13 | gw3 | t6 | erneuter Versand | urspruengliche Anfrage erneut senden |
| f14 | t6 | t7 | Sendehaken entfernt | Anfrage fuer Versandfunktion markiert |
| f15 | t7 | t8 | erledigt | Anfrage erneut versendet |
| f16 | t8 | gw4 | Status bekannt | Angebots- oder Beschaffungsstatus geprueft |
| f17 | gw4 | end_offer | Angebot eingetragen | Angebot liegt vor und wurde erfasst |
| f18 | gw4 | end_ordered | Teil bestellt | Angebot ist nicht mehr notwendig |
| f19 | gw4 | t10 | dauerhaft kein Angebot | Lieferant wird gesperrt |
| f20 | t10 | end_supplier_block | Uebergabe erfolgt | Lieferantensperre in EK-022 angestossen |

## BPMN-XML optional
```bpmn-xml
<!-- Wird erst nach validierter BPMN-MD-Notation erzeugt oder gepflegt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-16
- Werkzeug / Import: Projektgenerator `scripts/bpmn_from_process_md.py`; Layoutoptimierung `scripts/optimize_bpmn_layout_xml_95.py`; PDF-Render `scripts/render_bpmn_xml_to_pdf.py`
- Import erfolgreich: Projektvalidierung `scripts/validate_bpmn_xml.py` fuer Modell-XML und Layout-XML erfolgreich
- Zeichnung fachlich geprueft durch: offen
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-16, Score 9,75/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.visual.md`
- Optik-Abschlussbericht: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.abschluss.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-011-angebots-anmahnungen-versenden-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.preview.svg`
- Zeichnung fachlich geprueft durch: offen
- Offene Diagrammprobleme: keine harten Optikprobleme; ein leichter Ruecksprung bei Kante f16 ist dokumentiert und nicht sperrend.

## Offene Fragen
- Bewusst nicht weiter offen: Kollegin 3, versendender Einkaeufer und anderer Einkaeufer werden in BPMN als gemeinsame Lane `Einkauf` dargestellt; die Prioritaet steht in REG-EK-011-003.
- Bewusst entschieden: Die Lieferantensperre wird in EK-011 sichtbar als Uebergabe an EK-022 / Kreditorenkarte referenziert; die konkrete Sperrpflege bleibt fachlich Teil von EK-022.
- Detailfrage fuer spaetere Regeldatenbank: Ab welchem Schwellwert gilt ein Lieferant als dauerhaft nicht anbietend?

## Abnahmekriterien
- [x] Definition fachlich vollstaendig fuer BPMN-Gate
- [x] Regeln je Entscheidung erfasst oder bewusst als Detailregel verschoben
- [x] BPMN-MD-Notation fachlich ausreichend
- [x] BPMN-XML erzeugt
- [x] BPMN-Zeichnung optisch freigegeben
