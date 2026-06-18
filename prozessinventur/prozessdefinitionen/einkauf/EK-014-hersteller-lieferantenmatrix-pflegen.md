---
id: EK-014
abteilung: Einkauf
prozessname: "Hersteller-Lieferantenmatrix pflegen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-014-hersteller-lieferantenmatrix-pflegen.md"
inventur_status: beschrieben
definition_status: bpmn_erzeugt
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_bestanden
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-16
---

# Hersteller-Lieferantenmatrix pflegen - Prozessdefinition

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Prozessdefinitionsinterview angelegt.
Sie ist fachlich noch nicht definiert und noch nicht BPMN-bereit.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-014-hersteller-lieferantenmatrix-pflegen.md`.

## Interviewstand
- Status: in Bearbeitung
- Letzte Interviewfrage: Was passiert, wenn ein Lieferant aus der Matrix entfernt oder gesperrt wird?
- Ergebnis: Ausloeser sind ein neuer Lieferant, ein Lieferantenbesuch oder die Aenderungsmitteilung eines Lieferanten. Die Matrix wird durch die Einkaeufer gepflegt und entschieden. Der Vorgang ist fachlich fertig, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind. Die Matrix folgt der Realitaet: Wenn ein Lieferant Vertragsdistributor fuer einen Hersteller ist, wird er entsprechend in der Matrix hinterlegt. Wenn die Vertragsdistributor-Eigenschaft unklar ist, prueft der Einkaeufer auf der Herstellerseite nach. Bei einer Lieferantensperre muss die Matrix nicht angepasst werden. Bei echter Entfernung aus der Matrix laufen bestehende Anfragen zu Ende. Die Wirkung erfolgt zeitverzoegert; automatisch erzeugte Zeilen verschwinden beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs". Die Funktion wird einmal woechentlich von einem Einkaeufer aufgerufen. Broker werden nicht automatisch angefragt; auf der Kreditorenkarte wird "Nicht anfragen" hinterlegt und Broker-Anfragen werden manuell erstellt.
- Naechste beste Frage: BPMN-Zeichnung erzeugen und optisch pruefen.
- Offene Muss-Fragen: keine fuer BPMN-Grundmodell

## Kurzdefinition
- Zweck: aus Inventurquelle uebernehmen und im Interview schaerfen
- Startpunkt / Start-Event: Neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten liegt vor.
- Endpunkt(e) / End-Event(s): Zu einem Hersteller sind alle Vertragsdistributoren hinterlegt.
- Ergebnis / fachlicher Output: Hersteller-Lieferantenmatrix ist aktualisiert; die relevanten Vertragsdistributoren eines Herstellers sind hinterlegt und koennen als Anfrageziele genutzt werden. Bei Entfernung laufen bestehende Anfragen zu Ende; automatisch erzeugte Zeilen verschwinden zeitverzoegert ueber die Funktion "Erweiterung des Lieferantenkatalogs".
- In Scope: Pruefung, ob die Hersteller-Lieferantenmatrix angepasst werden muss; Pflege der Zuordnung Lieferant zu Herstellerartikel / Herstellervertretung in Navision; Auswirkung auf Anfrageziele; bewusste Nicht-Aenderung bei Lieferantensperre.
- Out of Scope: Lieferantensperre als eigener Stammdatenvorgang; diese erfordert keine automatische Matrixanpassung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Information ueber neuen Lieferant, Lieferantenbesuch oder Lieferanten-Aenderungsmitteilung ist im Einkauf angekommen.
- Prozessgrenze Ende: Die Matrixpflege endet, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind oder bewusst keine Anpassung erforderlich ist.
- Vorprozess(e): EK-022 Neuen Lieferanten qualifizieren und anlegen; EK-018 Lieferantenbesuche durchfuehren; Lieferantenmitteilung als externer Ausloeser; EK-013 Herstellerartikel freigeben als fachliche Voraussetzung fuer Zuordnung.
- Folgeprozess(e): EK-004 Anfragen erstellen und versenden; EK-005 Angebote auswerten und Lieferant auswaehlen.
- Externe Pools / Partner: Lieferant.
- Nachrichtenfluesse: Aenderungsmitteilung des Lieferanten; Information aus Lieferantenbesuch.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Matrix pruefen, entscheiden und pflegen | ja | gemeinsame fachliche Lane fuer die Einkaeufer |
| Lieferant | liefert Aenderungsmitteilung oder Information im Lieferantenbesuch | nein | externer Partner, kein interner Lane-Owner |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Ausloeser aufnehmen | Einkaeufer | neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung | Pruefanlass fuer Matrixpflege erkannt | REG-EK-014-001 | nein |
| t2 | Matrixanpassung pruefen | Einkaeufer | Lieferanteninformation, Herstellerartikel, Lieferantenstamm | Entscheidung, ob Matrix zu aendern ist | REG-EK-014-002 | nein |
| t3 | Vertragsdistributor auf Herstellerseite pruefen | Einkaeufer | unklare Lieferanteninformation, Herstellerseite | bestaetigte oder nicht bestaetigte Vertragsdistributor-Eigenschaft | REG-EK-014-008 | nein |
| t4 | Hersteller-Lieferantenmatrix pflegen | Einkaeufer | gepruefte Vertragsdistributor-Zuordnung | Matrix in Navision aktualisiert | REG-EK-014-003 | nein |
| t5 | Vollstaendigkeit Vertragsdistributoren pruefen | Einkaeufer | aktualisierte Matrix, Hersteller, Vertragsdistributoren | Entscheidung, ob alle Vertragsdistributoren hinterlegt sind | REG-EK-014-004 | nein |
| t6 | Kreditorenkarte Nicht anfragen pflegen | Einkaeufer | Broker-Lieferant, Kreditorenkarte | Broker wird nicht automatisch angefragt | REG-EK-014-007 | nein |
| t7 | Entfernung aus Matrix umsetzen | Einkaeufer | geaenderte Vertragsdistributor-Beziehung, Matrix | Lieferant ist aus Matrix entfernt | REG-EK-014-006 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Ist die Vertragsdistributor-Eigenschaft klar? | Einkaeufer | REG-EK-014-002, REG-EK-014-008 | ja -> Matrixentscheidung treffen; nein -> Herstellerseite pruefen | nein |
| gw2 | Welche Matrixwirkung ist erforderlich? | Einkaeufer | REG-EK-014-002, REG-EK-014-005, REG-EK-014-006, REG-EK-014-007 | aufnehmen/aendern -> Matrix pflegen; keine Aenderung -> Ende; Entfernung -> Matrix entfernen; Broker -> Kreditorenkarte "Nicht anfragen" pflegen | nein |
| gw3 | Sind alle Vertragsdistributoren zum Hersteller hinterlegt? | Einkaeufer | REG-EK-014-004 | ja -> Prozess fertig; nein -> Matrix weiter ergaenzen | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Hersteller-Lieferantenmatrix | Pflege der Zuordnung Lieferant zu Herstellerartikel / Herstellervertretung | Navision | Einkaeufer | ja |
| Systemfunktion | Erweiterung des Lieferantenkatalogs | erzeugt bzw. bereinigt automatisch erzeugte Lieferantenzeilen aus der Matrix; wird einmal woechentlich von einem Einkaeufer aufgerufen | Navision | Einkaeufer / Navision | ja |
| Datenobjekt | Lieferanteninformation | Ausloeser und Datenbasis fuer Pruefung | Lieferant / Lieferantenbesuch | Einkaeufer | ja |
| Datenobjekt | Herstellerartikel | fachlicher Zuordnungspunkt | Navision / Entwicklung | Einkaeufer | ja |
| Datenobjekt | Vertragsdistributor | Soll-Zuordnung zum Hersteller | Lieferanteninformation / Lieferantenstamm / Herstellerbezug | Einkaeufer | ja |
| Datenobjekt | Kreditorenkarte Feld "Nicht anfragen" | verhindert automatische Anfrage an Broker | Navision Kreditorenkarte | Einkaeufer | ja |
| Datenquelle | Herstellerseite | Pruefung der Vertragsdistributor-Eigenschaft bei unklarer Lieferanteninformation | Hersteller | Einkaeufer | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 | Neuer Lieferant | Lieferant wurde neu angelegt oder soll neu genutzt werden | Matrix pruefen und Lieferant zuordnen, wenn er real Vertragsdistributor ist | Alle Vertragsdistributoren zum Hersteller sind hinterlegt oder bewusst keine Anpassung erforderlich | REG-EK-014-001, REG-EK-014-002, REG-EK-014-004 | nein |
| ex2 | Lieferantenbesuch | Lieferantenbesuch liefert neue Information | Matrix pruefen und anpassen, wenn sich die reale Vertragsdistributor-Beziehung ergibt oder aendert | Alle Vertragsdistributoren zum Hersteller sind hinterlegt oder bewusst keine Anpassung erforderlich | REG-EK-014-001, REG-EK-014-002, REG-EK-014-004 | nein |
| ex3 | Aenderungsmitteilung Lieferant | Lieferant meldet geaenderte Linecard / Herstellervertretung / Liefermoeglichkeit | Matrix pruefen und anpassen, wenn sich die reale Vertragsdistributor-Beziehung ergibt oder aendert | Alle Vertragsdistributoren zum Hersteller sind hinterlegt oder bewusst keine Anpassung erforderlich | REG-EK-014-001, REG-EK-014-002, REG-EK-014-004 | nein |
| ex4 | Lieferantensperre | Lieferant wird gesperrt | keine automatische Matrixanpassung | Matrix bleibt unveraendert; Sperre wirkt ausserhalb der Matrix | REG-EK-014-005 | nein |
| ex5 | Echte Entfernung aus Matrix | Lieferant soll nicht mehr als Vertragsdistributor hinterlegt sein | Matrix wird angepasst, wenn notwendig; laufende Anfragen laufen zu Ende; automatisch erzeugte Zeilen verschwinden zeitverzoegert beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs" | laufende Anfragen beendet; automatisch erzeugte Zeilen zeitverzoegert bereinigt | REG-EK-014-002, REG-EK-014-006 | nein |
| ex6 | Broker-Ausnahme | Lieferant ist Broker | Kreditorenkarte wird mit "Nicht anfragen" gepflegt; Anfragen werden manuell erstellt und nicht automatisch | Broker wird nicht automatisch angefragt | REG-EK-014-007 | nein |
| ex7 | Vertragsdistributor-Eigenschaft unklar | Lieferanteninformation ist nicht eindeutig | Einkaeufer prueft auf der Herstellerseite nach | Vertragsdistributor-Eigenschaft ist bestaetigt oder nicht bestaetigt | REG-EK-014-008 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-014-regeln.md`
- Regel-IDs: REG-EK-014-001, REG-EK-014-002, REG-EK-014-003, REG-EK-014-004, REG-EK-014-005, REG-EK-014-006, REG-EK-014-007, REG-EK-014-008

## Uebergreifende Regeln
- Regel-IDs: keine fuer dieses BPMN-Grundmodell erforderlich

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Matrixpflege-Anlass liegt vor | Einkaeufer | REG-EK-014-001 | Neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten |
| t1 | userTask | Ausloeser aufnehmen | Einkaeufer | REG-EK-014-001 | Einkaeufer nimmt neuen Lieferanten, Lieferantenbesuch oder Aenderungsmitteilung als Pruefanlass auf |
| gw1 | exclusiveGateway | Vertragsdistributor klar? | Einkaeufer | REG-EK-014-002, REG-EK-014-008 | Entscheidung, ob die Vertragsdistributor-Eigenschaft aus der Information eindeutig ist |
| t2 | userTask | Herstellerseite pruefen | Einkaeufer | REG-EK-014-008 | Bei unklarer Information prueft der Einkaeufer die Vertragsdistributor-Eigenschaft auf der Herstellerseite |
| gw2 | exclusiveGateway | Welche Matrixwirkung? | Einkaeufer | REG-EK-014-002, REG-EK-014-005, REG-EK-014-006, REG-EK-014-007 | Entscheidung ueber Aufnahme/Aenderung, keine Aenderung, Entfernung oder Broker-Ausnahme |
| t3 | userTask | Matrix pflegen | Einkaeufer | REG-EK-014-003 | Vertragsdistributor-Zuordnung wird in Navision gepflegt |
| t4 | userTask | Vollstaendigkeit pruefen | Einkaeufer | REG-EK-014-004 | Einkaeufer prueft, ob alle Vertragsdistributoren zum Hersteller hinterlegt sind |
| gw3 | exclusiveGateway | Alle Vertragsdistributoren hinterlegt? | Einkaeufer | REG-EK-014-004 | Entscheidung, ob der Prozess fachlich fertig ist oder die Matrix weiter ergaenzt werden muss |
| t5 | userTask | Kreditorenkarte Nicht anfragen pflegen | Einkaeufer | REG-EK-014-007 | Broker wird ueber Kreditorenkarte aus automatischen Anfragen herausgenommen |
| t6 | userTask | Lieferant aus Matrix entfernen | Einkaeufer | REG-EK-014-006 | Echte Entfernung aus der Matrix; laufende Anfragen laufen zu Ende |
| t7 | serviceTask | Erweiterung Lieferantenkatalog laeuft woechentlich | Navision / Funktion | REG-EK-014-006 | Automatisch erzeugte Zeilen verschwinden zeitverzoegert beim woechentlichen Funktionsaufruf |
| end_ok | endEvent | Vertragsdistributoren hinterlegt | Einkaeufer | REG-EK-014-004 | Zu einem Hersteller sind alle Vertragsdistributoren hinterlegt |
| end_no_change | endEvent | Keine Matrixaenderung erforderlich | Einkaeufer | REG-EK-014-002, REG-EK-014-005 | Prozess endet bewusst ohne Matrixaenderung |
| end_broker | endEvent | Broker nicht automatisch angefragt | Einkaeufer | REG-EK-014-007 | Broker-Anfragen erfolgen manuell, nicht automatisch |
| end_removed | endEvent | Entfernung wirkt zeitverzoegert | Einkaeufer | REG-EK-014-006 | Matrixentfernung ist umgesetzt; automatisch erzeugte Zeilen werden zeitverzoegert bereinigt |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  | Pruefanlass liegt vor |
| f2 | t1 | gw1 |  | Lieferanteninformation aufgenommen |
| f3 | gw1 | gw2 | ja | Vertragsdistributor-Eigenschaft ist eindeutig |
| f4 | gw1 | t2 | nein | Vertragsdistributor-Eigenschaft ist unklar |
| f5 | t2 | gw2 |  | Herstellerseite wurde geprueft |
| f6 | gw2 | t3 | aufnehmen/aendern | Lieferant ist real Vertragsdistributor oder Vertragsdistributor-Beziehung hat sich geaendert |
| f7 | gw2 | end_no_change | keine Aenderung | Keine reale Vertragsdistributor-Aenderung oder Lieferantensperre ohne Matrixwirkung |
| f8 | gw2 | t6 | Entfernung | Lieferant soll nicht mehr als Vertragsdistributor hinterlegt sein |
| f9 | gw2 | t5 | Broker | Lieferant ist Broker und soll nicht automatisch angefragt werden |
| f10 | t3 | t4 |  | Matrix wurde gepflegt |
| f11 | t4 | gw3 |  | Vollstaendigkeit wurde geprueft |
| f12 | gw3 | end_ok | ja | Alle Vertragsdistributoren zum Hersteller sind hinterlegt |
| f13 | gw3 | t3 | nein | Weitere Vertragsdistributoren muessen ergaenzt werden |
| f14 | t5 | end_broker |  | Kreditorenkarte ist gepflegt |
| f15 | t6 | t7 |  | Matrixentfernung ist umgesetzt |
| f16 | t7 | end_removed |  | Automatische Zeilen werden zeitverzoegert bereinigt |

## BPMN-XML optional
```bpmn-xml
<!-- Wird erst nach validierter BPMN-MD-Notation erzeugt oder gepflegt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-16
- Werkzeug / Import: Projektgenerator `scripts/bpmn_from_process_md.py`, Layout-DI manuell optimiert, PDF-Rendering `scripts/render_bpmn_xml_to_pdf.py`
- Import erfolgreich: Projektvalidierung fuer Modell-XML und Layout-XML bestanden
- Zeichnung fachlich geprueft durch: Codex nach bestaetigten Angaben von Thomas
- Offene Diagrammprobleme: keine fachlichen Diagrammprobleme; optischer Resthinweis: Ruecksprung f13 ist fachlich gewollt
- Optikpruefung: 9,75/10, Gate 9,5 bestanden
- Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen.bpmn`
- Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen-layout.bpmn`
- Zeichnungs-PDF: `prozessinventur/bpmn/zeichnungen/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen-layout-95.pdf`
- Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen-beschreibung.pdf`

## Offene Fragen
- Bewusst nicht weiter offen: Fachlicher Startpunkt ist neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten.
- Bewusst nicht weiter offen: Die Einkaeufer pflegen und entscheiden die Hersteller-Lieferantenmatrix.
- Bewusst nicht weiter offen: Fachlicher Endzustand ist erreicht, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind.
- Bewusst nicht weiter offen: Eine Lieferantensperre erfordert keine Matrixanpassung.
- Bewusst nicht weiter offen: Bei echter Entfernung aus der Matrix laufen laufende Anfragen zu Ende; automatisch erzeugte Zeilen verschwinden zeitverzoegert ueber die Funktion "Erweiterung des Lieferantenkatalogs".
- Bewusst nicht weiter offen: Die Funktion "Erweiterung des Lieferantenkatalogs" wird einmal woechentlich von einem Einkaeufer aufgerufen.
- Bewusst nicht weiter offen: Broker werden nicht automatisch angefragt; auf der Kreditorenkarte wird "Nicht anfragen" hinterlegt und Broker-Anfragen werden manuell erstellt.
- Bewusst nicht weiter offen: Entscheidungskriterium fuer Aufnahme/Aenderung ist die reale Vertragsdistributor-Beziehung.
- Bewusst nicht weiter offen: Wenn die Vertragsdistributor-Eigenschaft unklar ist, prueft der Einkaeufer auf der Herstellerseite nach.
- Bewusst modelliert: Aufnahme/Aenderung, keine Aenderung, Entfernung und Broker-Ausnahme werden als sichtbare BPMN-Pfade gefuehrt.
- Detailgrad der spaeteren Regeldatenbank bleibt offen, ist aber kein Blocker fuer das BPMN-Grundmodell.

## Abnahmekriterien
- [x] Definition fachlich vollstaendig
- [x] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-Zeichnung importiert und geprueft
