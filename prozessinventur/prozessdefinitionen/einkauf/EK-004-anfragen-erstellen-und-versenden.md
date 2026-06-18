---
id: EK-004
abteilung: Einkauf
prozessname: "Anfragen erstellen und versenden"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-004-anfragen-erstellen-versenden.md"
inventur_status: beschrieben
definition_status: fachlich_geprueft
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaeufer"
letzte_aktualisierung: 2026-06-14
---

# Anfragen erstellen und versenden - Prozessdefinition

## Hinweis
Diese Datei ist ein vorlaeufiger Arbeitsstand aus der Inventurquelle.
Nach der neuen Gate-Regel vom 2026-06-14 duerfen BPMN-XML, Layout-XML und Zeichnung erst erzeugt bzw. freigegeben werden, wenn Prozess und entscheidungsrelevante Regeln vollstaendig genug sind.
Die bereits erzeugten EK-004-BPMN-Artefakte bleiben als historischer Arbeitsstand erhalten, sind aber fachlich ueberholt und nicht freigegeben.

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Letzte Interviewfrage: Koennen auch manuelle Einzelanfragen ausserhalb der Routine erstellt werden?
- Naechste beste Frage: Externen BPMN-Werkzeugimport oder offizielle XSD-Pruefung der aktuellen Layout-XML nachholen.
- Offene Muss-Fragen: keine zentrale EK-004-Muss-Frage bekannt

## Kurzdefinition
- Zweck: Fuer markierte Bedarfspositionen werden geschuetzte Excel-Anfragen erzeugt und per Mail an relevante Lieferanten versendet.
- Startpunkt / Start-Event: Eine Bedarfsposition hat aus EK-003 eine festgelegte Einkaufsmenge und der Einkaeufer hat den Anfragehaken manuell gesetzt.
- Endpunkt(e) / End-Event(s): Anfrage ist versendet. Zeilen mit voll abdeckender offener Rahmenmenge erhalten keinen Anfragehaken und liegen damit vor dem Start dieses Prozesses; bei Teilabdeckung wird der Anfragehaken gesetzt.
- Ergebnis / fachlicher Output: Versendete Lieferantenanfragen und aktualisierte offene Anfragemenge.
- In Scope: Markierung anfragepflichtiger Teile, sichtbare offene Rahmenmenge und Staffelmengen bei Rahmenteilen als Vorpruefung, Lieferantenteile/Herstelleroptionen, Excel-Anfragedatei, automatischer Mailversand, manuelle Einzelanfragen bei Kreditoren mit Eigenschaft "nicht Anfragen".
- Out of Scope: Angebotsauswertung, Lieferantenentscheidung, Preisverhandlung, Bestellung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Einkaufsmenge ist festgelegt und Position ist manuell zur Anfrage markiert.
- Prozessgrenze Ende: Anfrage ist versendet.
- Vorprozess(e): EK-003 Einkaufsmenge festlegen.
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswaehlen; EK-011 Angebots-Anmahnungen bei ausbleibender Antwort.
- Externe Pools / Partner: Lieferanten als Empfaenger der Anfrage.
- Nachrichtenfluesse: Anfrage-Mail mit geschuetzter Excel-Datei an Lieferant.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Markiert Anfragebedarf und verantwortet den fachlichen Ausloeser | ja | Hauptrolle |
| Systemroutine | Prueft markierte Positionen, erzeugt Anfrage-Dateien und versendet Mails | nein | Navision-/Custom-Routine |
| ERP-Verantwortlicher | Klaert sehr seltene technische Mailversandfehler trotz vorhandener Mailadresse | nein | Eskalationsrolle bei technischem Fehler |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Anfragepositionen markieren | Einkaeufer | festgelegte Einkaufsmenge, offene Rahmenmenge im Bestellvorschlag, Staffelmenge bei Rahmenteilen, Feld "Anfragen" | manuell markierte Anfragepositionen | REG-EK-004-001, REG-EK-004-002, REG-EK-004-009 | nein |
| t1a | Neuen Rahmen mit Entwicklung kurz abstimmen | Einkaeufer | Jahresverbrauch Vorjahr, Redesign-/Abkuendigungsrisiko, neues Rahmenvorhaben | bestaetigte oder angepasste Rahmenentscheidung | REG-EK-004-010 | nein |
| t3 | Lieferantenteile ermitteln | Systemroutine | Artikel, Herstellerteil, Lieferantenzuordnung | moegliche Lieferantenteile oder Rueckfrage an Entwicklung | REG-EK-004-003 | nein |
| t4 | Herstelleroptionen ermitteln | Systemroutine | Artikel ohne eindeutigen Herstellerteilbezug | Herstelleroptionen fuer Anfrage | REG-EK-004-004 | nein |
| t5 | Brokerfall bewerten | Einkaeufer | stark ueberschrittenes Bedarfsdatum, fehlende Lieferfaehigkeit der Vertragsdistributoren, gefaehrdete/ueberschrittene Verkaufstermine | Entscheidung Brokeranfrage ja/nein | REG-EK-004-005 | nein |
| t6 | Excel-Anfragen erzeugen | Systemroutine | erlaubte Lieferantenteile und Anfragepositionen | geschuetzte Excel-Anfragedateien | REG-EK-004-006 | nein |
| t6a | Manuelle Einzelanfrage erstellen | Einkaeufer | Broker/Kreditor mit Eigenschaft "nicht Anfragen" oder sonstiger manueller Anfragebedarf | manuell erstellte Anfrage | REG-EK-004-011 | nein |
| t7 | Anfragen per Mail versenden | Systemroutine | Excel-Anfragedateien, Lieferanten-Mailadressen | versendete Anfrage-Mails, Fehlermeldung wegen fehlender Mailadresse oder sehr seltener Mailversandfehler | REG-EK-004-007 | nein |
| t7a | Fehlende Mailadresse eintragen | Einkaeufer | Fehlermeldung mit fehlender Mailadresse | gepflegte Mailadresse | REG-EK-004-007 | nein |
| t7b | Mailversandfehler klaeren | ERP-Verantwortlicher | Mailversandfehler trotz vorhandener Mailadresse | geklaerte Versandstoerung | REG-EK-004-007 | nein |
| t8 | Menge in Anfrage aktualisieren | Systemroutine | versendete Anfragen | Flowfield "Menge in Anfrage" aktualisiert | REG-EK-004-008 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Anfrage erforderlich? | Einkaeufer | REG-EK-004-001, REG-EK-004-002, REG-EK-004-009, REG-EK-004-010 | ja -> Lieferantenteile ermitteln; nein -> keine Anfrage | nein |
| gw2 | Eindeutiger Herstellerteilbezug vorhanden? | Systemroutine | REG-EK-004-003, REG-EK-004-004 | ja -> Lieferantenteile nutzen; nein -> Herstelleroptionen anzeigen | nein |
| gw3 | Brokeranfrage fachlich zulaessig oder noetig? | Einkaeufer | REG-EK-004-005 | ja -> Brokerfall bewerten; nein -> nur erlaubte Lieferantenteile anfragen | nein |
| gw4 | Manuelle Einzelanfrage noetig? | Einkaeufer | REG-EK-004-011 | ja -> manuelle Einzelanfrage erstellen; nein -> Excel-Anfragen erzeugen | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Anfrage-Routine | Erzeugung und Versand der Anfragen | Navision Custom | Einkauf / Lieferant | ja |
| Datenobjekt | Feld "Anfragen" | Markiert Position fuer RFQ | EK-003 / Einkauf | EK-004 | ja |
| Datenobjekt | Offene Rahmenmenge | Sichtbare Entscheidungsinformation, ob Anfragehaken gesetzt wird | Bestellvorschlag / Rahmenbestellung | Einkaeufer | ja |
| Datenobjekt | Jahresverbrauch Vorjahr | Regelmenge fuer neuen Rahmen bei Rahmenteilen | Verbrauchshistorie / Navision | Einkaeufer | ja |
| Datenobjekt | Staffelmenge Rahmenteil | Mengenkondition, die bei Rahmenartikeln fuer Anfrage-/Bestellentscheidung relevant ist | Rahmenkondition / Preisstaffel | Einkaeufer | ja |
| Datenobjekt | Redesign- oder Abkuendigungsinformation | Ausnahmehinweis gegen automatische Rahmenbildung auf Basis Vorjahresverbrauch | Entwicklung / Produktwissen | Einkauf | ja |
| Datenobjekt | Bedarfsdatum | Entscheidungsinformation fuer moegliche Brokeranfrage, wenn Termin stark ueberschritten wird | Bestellvorschlag | Einkaeufer | ja |
| Datenobjekt | Verkaufstermin | Entscheidungsinformation fuer moegliche Brokeranfrage, wenn Verkaufstermine nicht eingehalten bzw. stark ueberschritten werden | Verkaufsauftrag / Bedarfskontext | Einkaeufer | ja |
| Datenobjekt | Flowfield "Menge in Anfrage" | Indikator fuer offene Anfragemenge | Navision | Einkauf / EK-005 | ja |
| Datenobjekt | Lieferantenteile | Grundlage fuer Anfrageempfaenger | Artikel-/Lieferantenstamm | EK-004 | ja |
| Datenobjekt | Herstelleroptionen | Alternative Anzeige bei unklarem Herstellerteilbezug | Artikelstamm | Lieferant / Einkauf | ja |
| Datenobjekt | Kreditor-Eigenschaft "nicht Anfragen" | Kennzeichnet Kreditoren, die nicht ueber die automatische Anfrage-Routine angefragt werden; manuelle Anfrage bleibt moeglich | Kreditorenkarte | Einkauf | ja |
| Nachricht | Anfrage-Mail mit Excel-Datei | Externer Anfrageversand | Systemroutine | Lieferant | ja |
| System/Fehlerfall | Mailversandfehler | Sehr seltener technischer Fehler trotz vorhandener Mailadresse | Mailversandroutine | ERP-Verantwortlicher | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Eindeutiger Herstellerteilbezug | Artikel verweist eindeutig auf Herstellerteil | Anfrage bezieht sich auf dieses Herstellerteil | Anfrage versendet | REG-EK-004-003 | nein |
| var2 | Mehrere Herstelleroptionen | kein eindeutiger Herstellerteilbezug | Anfrage zeigt alle Herstelleroptionen | Anfrage versendet | REG-EK-004-004 | nein |
| ex1 | Offene Rahmenmenge deckt Bedarf voll ab | Position ist ueber offene Rahmenmenge abgedeckt | Einkaeufer setzt keinen Anfragehaken; Position startet EK-004 nicht | keine Anfrage erzeugt | REG-EK-004-002 | nein |
| var3 | Offene Rahmenmenge deckt Bedarf nur teilweise ab | Rahmenmenge reicht nicht fuer gesamten Bedarf | Einkaeufer setzt Anfragehaken fuer weiteren Anfragebedarf | Anfrageprozess startet | REG-EK-004-002, REG-EK-004-009 | nein |
| var4 | Neuer Rahmen fuer Rahmenteil | Rahmenteil muss neu oder weiter gerahmt werden | Jahresverbrauchsmenge des Vorjahres wird als Regelmenge fuer weiteren Rahmen verwendet | weiterer Rahmen vorbereitet | REG-EK-004-009 | teilweise |
| ex4 | Redesign oder Abkuendigung absehbar | Geraet wird voraussichtlich redesignt oder abgekuendigt | Einkaeufer fragt Entwicklung kurz per Mail oder muendlich, bevor neuer Rahmen gebildet wird | Rahmenmenge bestaetigt, angepasst oder verworfen | REG-EK-004-010 | nein |
| ex5 | Lieferantenteil fehlt | Lieferantenteil ist fuer Anfrage nicht vorhanden | Entwicklung wird gebeten, das Teil einzutragen | Lieferantenteil ist nachgepflegt | REG-EK-004-003 | nein |
| ex6 | Mailadresse fehlt | System kann Anfrage-Mail nicht adressieren | Fehlermeldung mit fehlender Mailadresse; Einkaeufer traegt Mailadresse ein | Mailadresse ist nachgepflegt | REG-EK-004-007 | nein |
| ex7 | Mailversandfehler trotz vorhandener Mailadresse | Automatischer Mailversand schlaegt technisch fehl | ERP-Verantwortlicher wird eingeschaltet | Versandstoerung geklaert | REG-EK-004-007 | nein |
| ex2 | Brokerausnahme Elektronik | Bedarfsdatum stark ueberschritten, kein Vertragsdistributor kann liefern und Verkaufstermine sind nicht haltbar bzw. stark ueberschritten | Einkaeufer entscheidet, ob bei Brokern angefragt werden muss | Anfrage ggf. um Broker erweitert oder ohne Broker fortgefuehrt | REG-EK-004-005 | nein |
| var5 | Manuelle Einzelanfrage bei "nicht Anfragen" | Kreditor/Broker steht auf Eigenschaft "nicht Anfragen" oder eine Einzelanfrage soll bewusst manuell erfolgen | Einkaeufer erstellt manuelle Anfrage ausserhalb der automatischen Routine | manuelle Anfrage versendet | REG-EK-004-011 | nein |
| ex3 | Lieferant antwortet nicht | Angebotsfrist laeuft ohne Rueckmeldung ab | Folgeprozess EK-011 pruefen | Angebot offen |  | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md`
- Regel-IDs: REG-EK-004-001, REG-EK-004-002, REG-EK-004-003, REG-EK-004-004, REG-EK-004-005, REG-EK-004-006, REG-EK-004-007, REG-EK-004-008, REG-EK-004-009, REG-EK-004-010, REG-EK-004-011

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Einkaufsmenge ist festgelegt | Einkaeufer | REG-EK-004-001, REG-EK-004-002, REG-EK-004-009 | Folge aus EK-003; Einkaeufer prueft Anfragebedarf |
| t1 | userTask | Anfragepositionen markieren | Einkaeufer | REG-EK-004-001, REG-EK-004-002, REG-EK-004-009 | offene Rahmenmenge ist im Bestellvorschlag sichtbar; bei Vollabdeckung kein Haken, bei Teilabdeckung Haken |
| gw1 | exclusiveGateway | Anfrage erforderlich? | Einkaeufer | REG-EK-004-001, REG-EK-004-002 | Entscheidung anhand Anfragehaken und offener Rahmenmenge |
| t3 | serviceTask | Lieferantenteile ermitteln | Systemroutine | REG-EK-004-003 | moegliche Lieferantenteile finden |
| gw2 | exclusiveGateway | Eindeutiger Herstellerteilbezug vorhanden? | Systemroutine | REG-EK-004-003, REG-EK-004-004 | Herstellerbezug klaeren |
| t4 | serviceTask | Herstelleroptionen ermitteln | Systemroutine | REG-EK-004-004 | alle Herstelleroptionen anzeigen |
| gw3 | exclusiveGateway | Brokeranfrage zulaessig oder noetig? | Einkaeufer | REG-EK-004-005 | Elektronik-Ausnahme pruefen |
| t5 | userTask | Brokerfall bewerten | Einkaeufer | REG-EK-004-005 | Ausnahme bei Lieferproblem |
| gw4 | exclusiveGateway | Manuelle Einzelanfrage noetig? | Einkaeufer | REG-EK-004-011 | Kreditor mit nicht Anfragen oder sonstiger manueller Anfragebedarf |
| t6 | serviceTask | Excel-Anfragen erzeugen | Systemroutine | REG-EK-004-006 | geschuetzte Excel-Dateien |
| t6a | userTask | Manuelle Einzelanfrage erstellen | Einkaeufer | REG-EK-004-011 | fuer Kreditoren mit Eigenschaft "nicht Anfragen" oder manuellem Anfragebedarf |
| t7 | sendTask | Anfragen per Mail versenden | Systemroutine | REG-EK-004-007 | automatischer Mailversand |
| t7a | userTask | Fehlende Mailadresse eintragen | Einkaeufer | REG-EK-004-007 | Fehlerbehandlung bei fehlender Mailadresse |
| t7b | userTask | Mailversandfehler klaeren | ERP-Verantwortlicher | REG-EK-004-007 | sehr seltene technische Klaerung |
| t8 | serviceTask | Menge in Anfrage aktualisieren | Systemroutine | REG-EK-004-008 | Flowfield aktualisieren |
| end_ok | endEvent | Anfragen sind versendet | Systemroutine |  | Folgeprozess EK-005 |
| end_no_request | endEvent | Keine Anfrage erforderlich | Einkaeufer | REG-EK-004-002 | vollstaendig durch offene Rahmenmenge abgedeckt |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | gw1 |  |  |
| f3 | gw1 | end_no_request | nein | keine Anfrage erforderlich |
| f4 | gw1 | t3 | ja | Anfragehaken gesetzt |
| f6 | t3 | gw2 |  |  |
| f7 | gw2 | gw3 | ja | eindeutiger Herstellerteilbezug vorhanden |
| f8 | gw2 | t4 | nein | mehrere Herstelleroptionen anzeigen |
| f9 | t4 | gw3 |  |  |
| f10 | gw3 | t5 | ja | Brokerausnahme fachlich zulaessig oder noetig |
| f11 | t5 | gw4 |  |  |
| f11a | gw4 | t6a | ja | Kreditor/Broker steht auf "nicht Anfragen" oder manuelle Einzelanfrage sinnvoll |
| f11b | gw4 | t6 | nein | automatische Anfrage moeglich |
| f12 | gw3 | t6 | nein | Anfrage nur an erlaubte Lieferantenteile |
| f13 | t6 | t7 |  |  |
| f13a | t6a | t7 |  | manuelle Anfrage versenden |
| f14 | t7 | t8 |  |  |
| f14a | t7 | t7a | Fehler | Mailadresse fehlt |
| f14b | t7 | t7b | Fehler | Mailversandfehler trotz vorhandener Mailadresse |
| f14c | t7a | t7 |  | Mailversand erneut versuchen |
| f14d | t7b | t7 |  | Mailversand nach Klaerung erneut versuchen |
| f15 | t8 | end_ok |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-14
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- Status Modell-XML: nach bestandenem Prozess- und Regel-Gate neu erzeugt und technisch validiert
- XML-Datei: `prozessinventur/bpmn/xml/einkauf/EK-004-anfragen-erstellen-und-versenden.bpmn`
- XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`; enthaelt die aktuelle Logik ohne historischen Rahmenbestellungs-Gateway
- BPMN-Layout-XML neu erzeugt und optimiert am: 2026-06-14
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-004-anfragen-erstellen-und-versenden-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-14, Score 9.6/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht 9,5: `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.gate95.visual.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-004-anfragen-erstellen-und-versenden-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.gate95.svg`
- Werkzeug / Import: projektinternes XML- und PDF-Rendering; zusaetzlich BPMN-Toolimport mit `bpmn-moddle`
- Import erfolgreich: Projektvalidierung ja; BPMN-Toolimport am 2026-06-15 bestanden, 0 Warnungen, 1 Prozess, 1 Diagramm in der Layout-XML
- Zeichnung fachlich geprueft durch: Prozess- und Regel-Gate bestanden; optische Pruefung bestanden
- Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-2026-06-15.md`
- Offene Diagrammprobleme: Statische Optikpruefung meldet nur `large_canvas`; 9,5-Gate ist erreicht.

## Offene Fragen
- Keine zentrale offene Muss-Frage fuer EK-004 bekannt.

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-14
- Ergebnis Prozess-Gate: bestanden fuer Arbeitsstand EK-004
- Ergebnis Regel-Gate: bestanden fuer entscheidungsrelevante EK-004-Regeln
- Begruendung: Start, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen, Folgeprozesse und entscheidungsrelevante Regeln sind fuer EK-004 ausreichend beschrieben.
- Einschraenkung: Neue BPMN-XML, Layout-XML, PDF oder Zeichnung duerfen nur erzeugt werden, wenn Prozess- und Regel-Gate bestanden sind.
- Hinweis: Die vorhandenen EK-004-BPMN-Artefakte bleiben historisch, weil sie fachlich veraltet sind.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer Arbeitsstand bestaetigt
- [x] Regeln je Entscheidung ausreichend erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML nach bestandenem Prozess- und Regel-Gate neu erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [x] BPMN-Layout-XML mit BPMN-DI nach aktueller Modell-XML erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden; Score 9.6/10
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
