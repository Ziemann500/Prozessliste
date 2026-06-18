---
id: EK-025
abteilung: Einkauf
prozessname: "Bestellmenge erhoehen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-025-mengenerhöhung-beauftragen.md"
inventur_status: beschrieben
definition_status: inventur_geschaerft
regel_status: abgrenzung_dokumentiert
bpmn_status: nicht_bereit
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-15
---

# Bestellmenge erhoehen - Prozessdefinition

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Prozessdefinitionsinterview angelegt und wurde gegen die EK-010/EK-012-Massnahme `Zusatzbestellung Fehlmenge` abgeglichen.
Sie ist noch nicht BPMN-bereit, weil Start, Ende, Detailentscheidungen und Ausnahmen fuer eine Zeichnung noch nicht ausreichend modelliert sind.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-025-mengenerhöhung-beauftragen.md`.

## Interviewstand
- Status: Inventurstand geschaerft, nicht BPMN-bereit
- Letzte Interviewfrage: Wie ist EK-025 gegen die Zusatzbestellung aus EK-010/EK-012 abzugrenzen?
- Naechste beste Frage: Was ist fuer `Bestellmenge erhoehen` der eindeutige fachliche Startpunkt und der eindeutige fachliche Endzustand?
- Geklaerte Abgrenzung: Bei Mehrbedarf wird in der Regel eine weitere Bestellung angelegt; echte Erhoehung einer bestehenden Bestellung ist Ausnahme / Einzelfall. Zusatzbestellung der Fehlmenge aus EK-010/EK-012 fuehrt fachlich in diesen Prozess bzw. in EK-006 als Bestellausloesung.
- Geklaerte Rollenabgrenzung: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Offene Muss-Fragen fuer BPMN: Start, Ende, Lanes, Aktivitaeten, Gateways, Detailregeln, Ausnahmen, BPMN-Flows

## Kurzdefinition
- Zweck: Ein nachtraeglicher Mehrbedarf wird beschafft, wenn fuer denselben Artikel bereits eine Bestellung existiert oder eine Fehlmenge zusaetzlich gedeckt werden muss.
- Startpunkt / Start-Event: Mehrbedarf oder Fehlmenge wird erkannt; genauer BPMN-Start noch zu schaerfen.
- Endpunkt(e) / End-Event(s): Weitere Bestellung ist angestossen bzw. bestehende Bestellung wurde ausnahmsweise erhoeht; Folgeprozess EK-008 kann nach Lieferantenbestaetigung starten.
- Ergebnis / fachlicher Output: Weitere Bestellung fuer Mehrbedarf oder ausnahmsweise erhoehte bestehende Bestellmenge.
- In Scope: Pruefung des Mehrbedarfs, Entscheidung weitere Bestellung versus echte Mengenerhoehung, Anstoss EK-006, Beruecksichtigung der Reservierungswirkung.
- Out of Scope: Normale Erstbestellung ohne Bezug zu bestehender Bestellung; diese laeuft direkt ueber EK-006. Manuelle Reservierungskorrektur gehoert zu MW-002.

## BPMN-Abgrenzung
- Prozessgrenze Start: Nachtraeglicher Mehrbedarf oder Fehlmenge wird fuer einen Artikel sichtbar, zu dem bereits eine Bestellung oder Versorgungslage existiert.
- Prozessgrenze Ende: Weitere Bestellung ist ueber EK-006 angestossen oder bestehende Bestellung wurde ausnahmsweise erhoeht.
- Vorprozess(e): EK-010 Lieferanmahnung mit Massnahme Zusatzbestellung; EK-012 Fehlteilemanagement; Bestellvorschlag; interner Mehrbedarf aus Fertigungsauftrag oder Verkaufsauftrag.
- Folgeprozess(e): EK-006 Bestellung erzeugen und ausloesen; EK-008 Auftragsbestaetigung pflegen; MW-003/MW-004 Reservierungslauf kann Zusatzmenge reservieren.
- Externe Pools / Partner: Lieferant bei Bestaetigung oder Klaerung der zusaetzlichen Menge.
- Nachrichtenfluesse: Bestellung / geaenderte Bestellung an Lieferant; Auftragsbestaetigung vom Lieferant.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaufsleiter | Prueft Mehrbedarf, entscheidet Folgeweg und fuehrt zusaetzliche Materialbestellung, weitere Bestellung oder Mengenerhoehung durch bzw. stoesst sie an | ja | Owner fuer Zusatzbestellungen / zusaetzliche Materialbestellungen |
| Lieferant | Bestaetigt weitere Bestellung oder geaenderte Menge | nein | externe Kommunikation |
| Materialwirtschaft / System | Reservierungslauf kann Zusatzmenge nach Neubestellung/Zusatzbestellung reservieren | nein | kein manueller EK-025-Schritt |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Mehrbedarf oder Fehlmenge pruefen | Einkaufsleiter | Mehrbedarf, Fehlteilelage, bestehende Bestellung, Bedarfstraegerinfo | Entscheidungsvorbereitung | REG-EK-025-001 | ja |
| t2 | Folgeweg entscheiden | Einkaufsleiter | Mehrbedarf, bestehende Bestellung, Lieferant, Termin- und Preiswirkung | Entscheidung weitere Bestellung oder Mengenerhoehung | REG-EK-025-002 | ja |
| t3 | Weitere Bestellung ueber EK-006 anstossen | Einkaufsleiter | Mehrbedarf / Fehlmenge | Bestellausloesung in EK-006 | REG-EK-025-003 | ja |
| t4 | Bestehende Bestellung ausnahmsweise erhoehen | Einkaufsleiter | Entscheidung Mengenerhoehung, bestehende Bestellung | geaenderte Bestellmenge | REG-EK-025-004 | ja |
| t5 | Reservierungswirkung beruecksichtigen | Materialwirtschaft / System | weitere Bestellung oder Zusatzbestellung | Zusatzmenge kann durch Reservierungslauf reserviert werden | REG-EK-025-005 | ja |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Mehrbedarf beschaffen? | Einkaufsleiter | REG-EK-025-001 | ja -> Folgeweg entscheiden; nein -> Ende / keine Aktion | ja |
| gw2 | Weitere Bestellung oder bestehende Bestellung erhoehen? | Einkaufsleiter | REG-EK-025-002 | weitere Bestellung -> EK-006; Mengenerhoehung -> Bestellung aendern | ja |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| Datenobjekt | Mehrbedarf / Fehlmenge | Ausloeser fuer Zusatzbeschaffung | FA, VA, EK-010, EK-012, Bestellvorschlag | Einkauf | ja |
| System | Navision Bestellung | bestehende Bestellung pruefen oder Menge aendern | Einkauf / Navision | Einkauf / Lieferant | ja |
| System | EK-006 Bestellausloesung | Folgeprozess fuer weitere Bestellung | EK-025 | Lieferant | ja |
| Datenobjekt | Reservierungslage | Rueckwirkung: Zusatzbestellung kann spaeter reserviert werden | MW-003/MW-004 | Fehlteilemanagement | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Weitere Bestellung fuer Mehrbedarf | Mehrbedarf besteht und Standardweg ist sinnvoll | EK-006 ausloesen | weitere Bestellung angestossen | REG-EK-025-002, REG-EK-025-003 | ja |
| var2 | Bestehende Bestellung wird erhoeht | Einzelfall, in dem Erhoehung sinnvoll ist | Bestellung in Navision aendern und Lieferant klaeren | Bestellmenge erhoeht | REG-EK-025-004 | ja |
| ex1 | Lieferant kann Mehrbedarf nicht rechtzeitig liefern | Zusatzbedarf ist terminkritisch | Fehlteileklaerung / alternative Beschaffung | EK-012 oder Alternativbeschaffung | REG-EK-025-001 | ja |
| ex2 | Reservierung soll auf Zusatzmenge greifen | Zusatzbestellung / weitere Bestellung ist angelegt | Reservierungslauf kann reservieren | Reservierung durch MW-003/MW-004 moeglich | REG-EK-025-005 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-025-regeln.md`
- Regel-IDs: REG-EK-025-001, REG-EK-025-002, REG-EK-025-003, REG-EK-025-004, REG-EK-025-005

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | offen | offen |  | Start-Event im Interview definieren |
| end_ok | endEvent | offen | offen |  | End-Event im Interview definieren |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | end_ok | vorlaeufig | nur Platzhalter, nicht BPMN-bereit |

## BPMN-XML optional
```bpmn-xml
<!-- Wird erst nach validierter BPMN-MD-Notation erzeugt oder gepflegt. -->
```

## Zeichnungspruefung
- XML erzeugt am: offen
- Werkzeug / Import: offen
- Import erfolgreich: offen
- Zeichnung fachlich geprueft durch: offen
- Offene Diagrammprobleme: offen

## Offene Fragen
- Was ist der fachliche Startpunkt?
- Was ist der fachliche Endzustand?
- Wann wird die bestehende Bestellung tatsaechlich erhoeht statt eine weitere Bestellung anzulegen?
- Aendert sich der Preis durch Preisstaffeln oder geaenderte Lieferbedingungen?
- Welche Lieferantenreaktion oder AB-Aenderung muss als eigener Pfad sichtbar sein?
- Keine offene Frage zur Standardabgrenzung: In der Regel wird eine weitere Bestellung angelegt; echte Mengenerhoehung ist Ausnahme.
- Keine offene Frage zur Reservierungswirkung auf Mindestniveau: Zusatzbestellung oder weitere Bestellung kann durch den Reservierungslauf reserviert werden.
- Keine offene Frage zur Rollenabgrenzung: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.

## Abnahmekriterien
- [ ] Definition fachlich vollstaendig
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [ ] BPMN-MD-Notation validiert
- [ ] BPMN-XML erzeugt
- [ ] BPMN-Zeichnung importiert und geprueft
