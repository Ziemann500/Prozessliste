---
id: EK-010
abteilung: Einkauf
prozessname: "Lieferanmahnungen versenden"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-010-lieferanmahnungen-versenden.md"
inventur_status: beschrieben
definition_status: ausreichend_fuer_bpmn_gate
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_bestanden
interviewer: ""
fachlicher_owner: "Einkaeuferin (Kollegin 3)"
letzte_aktualisierung: 2026-06-15
---

# Lieferanmahnungen versenden - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle vorstrukturiert.
Das Vorgehen ist analog zu EK-009 AB-Anmahnungen: manueller Start durch Einkauf, Navision-Unterstuetzung beim Finden und Senden, weitere Mahnung bei fehlender Antwort, letzte Eskalation per Anruf.
Die Uebergabe an EK-012 erfolgt in EK-010 nur, wenn der Artikel ueberfaellig ist. Nach der Uebergabe muss eine Massnahme entschieden werden; die Entscheidung erfolgt analog zur freien Folgehandlungsentscheidung bei EK-008 AB-Pflege. Bestaetigte Massnahmen sind Storno der Bestellung und Bestellung woanders, Zusatzbestellung der eventuellen Fehlmenge, Verschieben des Fertigungsauftrags oder Verschieben des Verkaufsauftrags. Die Massnahmen haben unmittelbaren Einfluss auf das Fehlteilemanagement und auf die Reservierungen, weil sie die offene Versorgungslage, Prioritaet, Terminlage oder Reservierungslage des Fehlteils veraendern. Die Nachverfolgung der Massnahmen wird letztlich ueber das Fehlteilemanagement sichergestellt. Bei Fehlteilen wird versucht, den Liefertermin vorzuziehen.
Durch die Vertiefung von EK-012 ist geklaert: Bei FA-/VA-Verschiebung wird kein Beleg storniert, sondern ein Reservierungsposten; der Verschiebeversuch fuehrt zu einer Meldung `Reservierungsposten vorhanden` und dieselbe Person muss den Reservierungsposten stornieren, damit die Verschiebung fortgesetzt werden kann.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Letzte Interviewfrage: Wann wird ein kritisches Teil aus der Lieferanmahnung an EK-012 Fehlteileliste / Fehlteile-Meeting uebergeben?
- Bestaetigte Erkenntnis: Das Vorgehen ist analog zu EK-009 AB-Anmahnungen.
- Bestaetigte Erkenntnis: Die Routine wird manuell durch den Einkauf gestartet. Navision unterstuetzt beim Finden der betroffenen Bestellungen und beim Senden der Lieferanmahnungen.
- Bestaetigte Erkenntnis: Wenn der Lieferant nicht antwortet, bekommt er eine weitere Lieferanmahnung. Letzte Eskalation ist ein Anruf.
- Bestaetigte Erkenntnis: Uebergabe an EK-012 erfolgt in EK-010 nur, wenn der Artikel ueberfaellig ist.
- Bestaetigte Erkenntnis: Nach Uebergabe an den Fehlteileprozess muss eine Massnahme analog EK-008 AB-Pflege entschieden werden.
- Bestaetigte Erkenntnis: Massnahmeoptionen sind Storno der Bestellung und Bestellung woanders, Zusatzbestellung der eventuellen Fehlmenge, Verschieben des Fertigungsauftrags oder Verschieben des Verkaufsauftrags.
- Bestaetigte Erkenntnis: Die Umsetzung der entschiedenen Massnahmen liegt beim Einkauf, weil der Einkauf fuer die Versorgung verantwortlich ist.
- Bestaetigte Erkenntnis: Die Massnahmen haben unmittelbaren Einfluss auf das Fehlteilemanagement, weil sie die offene Versorgungslage, Prioritaet oder Terminlage des Fehlteils veraendern.
- Bestaetigte Erkenntnis: Die Massnahmen haben unmittelbaren Einfluss auf die Reservierungen.
- Bestaetigte Erkenntnis: Die Nachverfolgung der Massnahmen wird letztlich ueber das Fehlteilemanagement sichergestellt.
- Bestaetigte Erkenntnis: Bei Fehlteilen wird versucht, den Liefertermin vorzuziehen.
- Bestaetigte Erkenntnis aus EK-012: Bei FA-/VA-Verschiebung wird kein Beleg storniert, sondern ein Reservierungsposten. Die verschiebende Person storniert den Reservierungsposten nach der Meldung `Reservierungsposten vorhanden`.
- Naechste beste Frage: Soll EK-012 Fehlteilemanagement / Fehlteileliste als naechster Prozess vertieft werden?
- Offene Muss-Fragen: keine fuer BPMN-Gate

## Kurzdefinition
- Zweck: Lieferanten werden angemahnt, wenn ein bestaetigter Liefertermin ueberschritten ist und die Ware noch nicht eingegangen ist.
- Startpunkt / Start-Event: Einkaeuferin startet die Lieferanmahnroutine manuell.
- Endpunkt(e) / End-Event(s): Lieferanmahnung ist versendet; neuer Liefertermin geht ein und wird in EK-008 gepflegt; weitere Lieferanmahnung ist versendet; Lieferant wurde als letzte Eskalation angerufen; bei ueberfaelligem Artikel ist die Uebergabe an EK-012 erfolgt und eine konkrete Massnahme entschieden.
- Ergebnis / fachlicher Output: Lieferant erhaelt Lieferanmahnung per Mail; ggf. neuer Liefertermin; ggf. weitere Lieferanmahnung; ggf. Eskalation per Telefon; bei ueberfaelligem Artikel ggf. Fehlteileprozess mit entschiedener Massnahme: Storno/Neubestellung, Zusatzbestellung Fehlmenge, FA-Verschiebung oder VA-Verschiebung. Die Nachverfolgung laeuft ueber das Fehlteilemanagement.
- In Scope: manueller Start durch Einkauf, systemseitige Ermittlung ueberfaelliger Bestellungen, systemseitig unterstuetzter Versand der Lieferanmahnungen, weitere Lieferanmahnung, letzte Eskalation per Anruf.
- Out of Scope: Auftragsbestaetigung / Terminpflege (EK-008), Fehlteileliste und Fehlteile-Meeting (EK-012).

## BPMN-Abgrenzung
- Prozessgrenze Start: Einkaeuferin startet die Lieferanmahnroutine manuell.
- Prozessgrenze Ende: Lieferanmahnung ist versendet, neuer Termin wird fuer EK-008 weitergegeben, weitere Lieferanmahnung ist versendet, Anruf ist erfolgt oder nach Uebergabe an EK-012 ist eine Massnahme entschieden.
- Vorprozess(e): EK-008 Auftragsbestaetigung pflegen.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen bei neuem Liefertermin; EK-012 Fehlteileliste / Fehlteile-Meeting bei ueberfaelligem Artikel; EK-021 Liefertermin vorziehen bei Fehlteilen.
- Externe Pools / Partner: Lieferant als Empfaenger der Lieferanmahnung und Telefonpartner.
- Nachrichtenfluesse: Lieferanmahnung per Mail an Lieferant; neuer Liefertermin vom Lieferanten; Telefonkontakt.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeuferin Lieferanmahnungen | Startet die Routine manuell, verantwortet Ueberwachung, Anmahnung und Eskalation | ja | Kollegin 3 |
| Verantwortlicher Einkaeufer | Entscheidet nach Uebergabe an den Fehlteileprozess analog EK-008 ueber die Massnahme und setzt sie um | nein | Einkauf traegt die Versorgungsverantwortung; Nachverfolgung ueber Fehlteilemanagement |
| Navision | Unterstuetzt bei der Ermittlung ueberfaelliger Bestellungen und beim Mailversand | nein | System, keine eigene BPMN-Lane |
| Lieferant | Empfaengt Anmahnung, nennt ggf. neuen Liefertermin | nein | externer Partner |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Lieferanmahnroutine manuell starten | Einkaeuferin Lieferanmahnungen | woechentlicher Pruefanlass / Arbeitsroutine | Routine gestartet | REG-EK-010-001 | nein |
| t2 | Ueberfaellige Bestellungen finden lassen | Einkaeuferin Lieferanmahnungen | Bestellungen mit bestaetigtem Liefertermin, Wareneingangsstatus | Liste ueberfaelliger Bestellungen | REG-EK-010-002 | nein |
| t3 | Lieferanmahnungen senden | Einkaeuferin Lieferanmahnungen | ueberfaellige Bestellung, Lieferant | Lieferanmahnung versendet | REG-EK-010-003 | nein |
| t4 | Neuen Liefertermin an EK-008 uebergeben | Einkaeuferin Lieferanmahnungen | Rueckmeldung Lieferant | Terminpflege in EK-008 ausgeloest | REG-EK-010-004 | nein |
| t5 | Weitere Lieferanmahnung senden | Einkaeuferin Lieferanmahnungen | weiter fehlende Antwort / fehlender Termin | weitere Lieferanmahnung versendet | REG-EK-010-005 | nein |
| t6 | Lieferant anrufen | Einkaeuferin Lieferanmahnungen | weiter fehlende Antwort nach weiterer Lieferanmahnung | Lieferant telefonisch eskaliert | REG-EK-010-006 | nein |
| t7 | Ueberfaelligen Artikel an Fehlteileprozess uebergeben | Einkaeuferin Lieferanmahnungen | Artikel ist ueberfaellig | Uebergabe an EK-012 | REG-EK-010-007 | nein |
| t8 | Massnahme entscheiden | Verantwortlicher Einkaeufer | Uebergabe an EK-012, ueberfaelliger Artikel, Bedarfssituation | Entscheidung ueber Massnahme | REG-EK-010-009 | nein |
| t9 | Bestellung stornieren und woanders bestellen | Verantwortlicher Einkaeufer | Entscheidung Storno / Neubeschaffung | Storno und Neubestellung durch Einkauf umgesetzt bzw. angestossen | REG-EK-010-010 | nein |
| t10 | Zusatzbestellung Fehlmenge ausloesen | Verantwortlicher Einkaeufer | Entscheidung Zusatzbestellung | Zusatzbestellung der Fehlmenge durch Einkauf umgesetzt bzw. angestossen | REG-EK-010-011 | nein |
| t11 | Fertigungsauftrag verschieben | Verantwortlicher Einkaeufer | Entscheidung FA verschieben | FA-Verschiebung durch Einkauf umgesetzt bzw. angestossen | REG-EK-010-012 | nein |
| t12 | Verkaufsauftrag verschieben | Verantwortlicher Einkaeufer | Entscheidung VA verschieben | VA-Verschiebung durch Einkauf umgesetzt bzw. angestossen | REG-EK-010-013 | nein |
| t13 | Fehlteilemanagement aktualisieren | Verantwortlicher Einkaeufer | umgesetzte bzw. angestossene Massnahme | Versorgungslage, Prioritaet, Terminlage oder Reservierungslage im Fehlteilemanagement aktualisiert | REG-EK-010-014 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Gibt es ueberfaellige Bestellungen? | Einkaeuferin Lieferanmahnungen | REG-EK-010-002 | ja -> Lieferanmahnung senden; nein -> Prozess endet ohne Versand | nein |
| gw2 | Antwortet Lieferant nach Lieferanmahnung mit neuem Termin? | Einkaeuferin Lieferanmahnungen | REG-EK-010-004, REG-EK-010-005 | ja -> EK-008 Terminpflege; nein -> weitere Lieferanmahnung senden | nein |
| gw3 | Antwortet Lieferant nach weiterer Lieferanmahnung mit neuem Termin? | Einkaeuferin Lieferanmahnungen | REG-EK-010-004, REG-EK-010-006 | ja -> EK-008 Terminpflege; nein -> Lieferant anrufen | nein |
| gw4 | Artikel ueberfaellig? | Einkaeuferin Lieferanmahnungen | REG-EK-010-007 | ja -> EK-012; nein -> Prozess endet nach Anruf | nein |
| gw5 | Welche Massnahme wird entschieden? | Verantwortlicher Einkaeufer | REG-EK-010-009, REG-EK-010-010, REG-EK-010-011, REG-EK-010-012, REG-EK-010-013 | Storno/Neubestellung -> Storno und Bestellung woanders; Zusatzbestellung -> Fehlmenge bestellen; FA verschieben -> Fertigungsauftrag verschieben; VA verschieben -> Verkaufsauftrag verschieben | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision | Lieferueberwachung, offene Bestellungen, bestaetigter Liefertermin, Wareneingangsstatus, Mailversandunterstuetzung | Einkauf | Einkauf / Lieferant | ja |
| Datenobjekt | Bestellung mit ueberschrittenem Liefertermin | Grundlage fuer Lieferanmahnung | Navision | Einkauf | ja |
| Datenobjekt | Wareneingangsstatus | Prueft, ob Ware trotz Termin noch offen ist | Navision / Lagerbuchung | Einkauf | ja |
| Nachricht | Lieferanmahnung | Mahnung wegen ueberschrittenem Liefertermin | Einkauf / Navision | Lieferant | ja |
| Nachricht | Neuer Liefertermin | Rueckmeldung des Lieferanten | Lieferant | Einkauf / EK-008 | ja |
| Nachricht | Anruf beim Lieferanten | Letzte Eskalation bei ausbleibender Antwort | Einkauf | Lieferant | ja |
| Folgekontrolle | Fehlteilemanagement | Wird durch die entschiedene Massnahme unmittelbar beeinflusst und stellt die Nachverfolgung sicher | Einkauf / Fehlteileprozess | Einkauf / beteiligte Bereiche | ja |
| Datenobjekt | Reservierung | Wird durch Massnahmen wie Storno/Neubestellung, Zusatzbestellung oder Verschiebung von Fertigungs-/Verkaufsauftrag unmittelbar beeinflusst | Navision / Materialwirtschaft | Fehlteilemanagement / MW-002 / MW-003 / MW-004 | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Ueberfaellige Bestellung vorhanden | Liefertermin ueberschritten, Ware nicht eingegangen | Lieferanmahnung senden | Lieferant angemahnt | REG-EK-010-002, REG-EK-010-003 | nein |
| var2 | Keine ueberfaellige Bestellung vorhanden | Routine findet keine passende Bestellung | kein Mailversand | Prozess ohne Versand beendet | REG-EK-010-002 | nein |
| ex1 | Lieferant nennt neuen Termin | Rueckmeldung nach Lieferanmahnung oder weiterer Lieferanmahnung | Termin an EK-008 uebergeben | neuer Termin wird gepflegt | REG-EK-010-004 | nein |
| ex2 | Lieferant antwortet nach erster Lieferanmahnung nicht | Mahnung fuehrt nicht zu Termin | weitere Lieferanmahnung senden | Lieferant erneut angemahnt | REG-EK-010-005 | nein |
| ex3 | Lieferant antwortet auch nach weiterer Lieferanmahnung nicht | Weitere Mahnung fuehrt nicht zu Termin | Lieferant anrufen | Letzte Eskalation erfolgt | REG-EK-010-006 | nein |
| ex4 | Artikel ist ueberfaellig | Artikel ist ueberfaellig | Uebergabe an EK-012, danach Massnahme analog EK-008 entscheiden | konkrete Massnahme entschieden | REG-EK-010-007, REG-EK-010-009 | nein |
| ex6 | Storno und Bestellung woanders | Massnahmeentscheidung | Einkauf storniert die Bestellung und bestellt woanders | Folgeprozesse EK-024 und EK-006 durch Einkauf umgesetzt bzw. angestossen | REG-EK-010-010 | nein |
| ex7 | Zusatzbestellung Fehlmenge | Massnahmeentscheidung | Einkauf loest Zusatzbestellung der eventuellen Fehlmenge aus | Zusatzbestellung durch Einkauf umgesetzt bzw. angestossen | REG-EK-010-011 | nein |
| ex8 | Fertigungsauftrag verschieben | Massnahmeentscheidung | Einkauf setzt bzw. veranlasst die Verschiebung des Fertigungsauftrags | Fertigungsauftrag wird verschoben bzw. zur Verschiebung uebergeben | REG-EK-010-012 | nein |
| ex9 | Verkaufsauftrag verschieben | Massnahmeentscheidung | Einkauf setzt bzw. veranlasst die Verschiebung des Verkaufsauftrags | Verkaufsauftrag wird verschoben bzw. zur Verschiebung uebergeben | REG-EK-010-013 | nein |
| ex10 | Rueckwirkung auf Fehlteilemanagement und Reservierungen | Massnahme ist entschieden und durch Einkauf umgesetzt bzw. angestossen | Fehlteilemanagement wird aktualisiert; Massnahme veraendert die offene Versorgungslage, Prioritaet, Terminlage oder Reservierungslage | Versorgungslage und Reservierungswirkung bleiben im Fehlteilemanagement sichtbar und nachverfolgbar | REG-EK-010-014 | nein |
| ex5 | Fehlteil ist noch nicht ueberfaellig | Fehlteil wurde gemeldet oder Reservierung fehlt, aber Artikel ist nicht ueberfaellig | Liefertermin vorziehen versuchen | Folgeprozess EK-021 | REG-EK-010-008 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-010-regeln.md`
- Regel-IDs: REG-EK-010-001, REG-EK-010-002, REG-EK-010-003, REG-EK-010-004, REG-EK-010-005, REG-EK-010-006, REG-EK-010-007, REG-EK-010-008, REG-EK-010-009, REG-EK-010-010, REG-EK-010-011, REG-EK-010-012, REG-EK-010-013, REG-EK-010-014

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Lieferanmahnung pruefen | Einkaeuferin Lieferanmahnungen | REG-EK-010-001 | Einkauf startet die Routine manuell |
| t1 | userTask | Lieferanmahnroutine manuell starten | Einkaeuferin Lieferanmahnungen | REG-EK-010-001 | Einkaeuferin stoesst die Routine an |
| t2 | serviceTask | Ueberfaellige Bestellungen finden | Einkaeuferin Lieferanmahnungen | REG-EK-010-002 | Navision unterstuetzt beim Finden |
| gw1 | exclusiveGateway | Ueberfaellige Bestellungen vorhanden? | Einkaeuferin Lieferanmahnungen | REG-EK-010-002 | Entscheidung, ob Lieferanmahnungen gesendet werden |
| t3 | sendTask | Lieferanmahnungen senden | Einkaeuferin Lieferanmahnungen | REG-EK-010-003 | Einkauf initiiert den Versand; Navision unterstuetzt |
| gw2 | exclusiveGateway | Lieferant antwortet? | Einkaeuferin Lieferanmahnungen | REG-EK-010-004, REG-EK-010-005 | Entscheidung nach erster Lieferanmahnung |
| t4 | userTask | Neuen Termin an EK-008 uebergeben | Einkaeuferin Lieferanmahnungen | REG-EK-010-004 | Terminpflege erfolgt in EK-008 |
| t5 | sendTask | Weitere Lieferanmahnung senden | Einkaeuferin Lieferanmahnungen | REG-EK-010-005 | Lieferant erhaelt weitere Lieferanmahnung |
| gw3 | exclusiveGateway | Lieferant antwortet nach weiterer Anmahnung? | Einkaeuferin Lieferanmahnungen | REG-EK-010-004, REG-EK-010-006 | Entscheidung vor letzter Eskalation |
| t6 | userTask | Lieferant anrufen | Einkaeuferin Lieferanmahnungen | REG-EK-010-006 | Letzte Eskalation per Telefon |
| gw4 | exclusiveGateway | Artikel ueberfaellig? | Einkaeuferin Lieferanmahnungen | REG-EK-010-007, REG-EK-010-008 | Entscheidung ueber EK-012 oder Terminvorziehung |
| t7 | userTask | An Fehlteileprozess uebergeben | Einkaeuferin Lieferanmahnungen | REG-EK-010-007 | Uebergabe an EK-012, wenn der Artikel ueberfaellig ist |
| t8 | userTask | Massnahme entscheiden | Verantwortlicher Einkaeufer | REG-EK-010-009 | Nach Uebergabe an EK-012 wird analog EK-008 ueber die Massnahme entschieden |
| gw5 | exclusiveGateway | Welche Massnahme? | Verantwortlicher Einkaeufer | REG-EK-010-009, REG-EK-010-010, REG-EK-010-011, REG-EK-010-012, REG-EK-010-013 | Entscheidung zwischen Storno/Neubestellung, Zusatzbestellung, FA-Verschiebung oder VA-Verschiebung |
| t9 | userTask | Storno und Bestellung woanders | Verantwortlicher Einkaeufer | REG-EK-010-010 | Einkauf storniert die Bestellung und stoesst Ersatzbestellung bei anderem Lieferanten an |
| t10 | userTask | Zusatzbestellung Fehlmenge | Verantwortlicher Einkaeufer | REG-EK-010-011 | Einkauf bestellt die eventuelle Fehlmenge zusaetzlich |
| t11 | userTask | Fertigungsauftrag verschieben | Verantwortlicher Einkaeufer | REG-EK-010-012 | Einkauf setzt bzw. veranlasst die Verschiebung des Fertigungsauftrags |
| t12 | userTask | Verkaufsauftrag verschieben | Verantwortlicher Einkaeufer | REG-EK-010-013 | Einkauf setzt bzw. veranlasst die Verschiebung des Verkaufsauftrags |
| t13 | userTask | Fehlteilemanagement aktualisieren | Verantwortlicher Einkaeufer | REG-EK-010-014 | Einkauf aktualisiert die Rueckwirkung der Massnahme auf Versorgungslage, Prioritaet, Terminlage oder Reservierungslage im Fehlteilemanagement |
| end_none | endEvent | Keine Lieferanmahnung erforderlich | Einkaeuferin Lieferanmahnungen | REG-EK-010-002 | keine ueberfaellige Bestellung |
| end_ek008a | endEvent | Terminpflege in EK-008 | Einkaeuferin Lieferanmahnungen | REG-EK-010-004 | Folgeprozess EK-008 |
| end_phone | endEvent | Lieferant angerufen | Einkaeuferin Lieferanmahnungen | REG-EK-010-006 | Telefonat erfolgt |
| end_fm | endEvent | Fehlteilemanagement aktualisiert | Verantwortlicher Einkaeufer | REG-EK-010-014 | Rueckwirkung der Massnahme auf Fehlteilemanagement und Reservierungen ist sichtbar |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | gw1 |  |  |
| f4 | gw1 | t3 | ja | ueberfaellige Bestellung vorhanden |
| f5 | gw1 | end_none | nein | keine ueberfaellige Bestellung |
| f6 | t3 | gw2 |  |  |
| f7 | gw2 | t4 | ja | neuer Liefertermin geht ein |
| f8 | t4 | end_ek008a |  |  |
| f9 | gw2 | t5 | nein | Lieferant antwortet nicht |
| f10 | t5 | gw3 |  |  |
| f11 | gw3 | t4 | ja | neuer Liefertermin geht ein |
| f12 | gw3 | t6 | nein | Lieferant antwortet weiter nicht |
| f13 | t6 | gw4 |  |  |
| f14 | gw4 | t7 | ja | Artikel ist ueberfaellig |
| f15 | t7 | t8 |  | Uebergabe an Fehlteileprozess erfolgt |
| f16 | gw4 | end_phone | nein | Artikel nicht ueberfaellig; bei Fehlteil ggf. Liefertermin vorziehen in EK-021 |
| f17 | t8 | gw5 |  | Massnahmeentscheidung liegt vor |
| f18 | gw5 | t9 | Storno/Neubestellung | Bestellung stornieren und woanders bestellen |
| f19 | t9 | t13 |  | Storno / Neubestellung beeinflusst Fehlteilemanagement |
| f20 | gw5 | t10 | Zusatzbestellung | eventuelle Fehlmenge zusaetzlich bestellen |
| f21 | t10 | t13 |  | Zusatzbestellung beeinflusst Fehlteilemanagement |
| f22 | gw5 | t11 | FA verschieben | Fertigungsauftrag verschieben |
| f23 | t11 | t13 |  | FA-Verschiebung beeinflusst Fehlteilemanagement |
| f24 | gw5 | t12 | VA verschieben | Verkaufsauftrag verschieben |
| f25 | t12 | t13 |  | VA-Verschiebung beeinflusst Fehlteilemanagement |
| f26 | t13 | end_fm |  | Fehlteilemanagement aktualisiert |

## Zeichnungspruefung
- XML erzeugt / Layout-XML erzeugt am: 2026-06-15
- Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-010-lieferanmahnungen-versenden.bpmn`
- Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-010-lieferanmahnungen-versenden-layout.bpmn`
- XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-15, Score 9.6/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht: `reports/bpmn-optik/EK-010-lieferanmahnungen-versenden-layout.visual.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-010-lieferanmahnungen-versenden-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-010-lieferanmahnungen-versenden-layout-preview.svg`
- PNG-Vorschau Layout-XML: `reports/bpmn-optik/EK-010-lieferanmahnungen-versenden-layout-preview-full.png`
- Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-010-lieferanmahnungen-versenden-beschreibung.pdf`
- Offene Diagrammprobleme: keine Sperrkriterien; Resthinweis `large_canvas` wegen vier sichtbarer Massnahmezweige und gemeinsamem Rueckwirkungsschritt `Fehlteilemanagement aktualisieren`, Score bleibt ueber Gate.

## Offene Fragen
- Wer kontrolliert das Ergebnis der Routine bzw. Versandfehler?
- Wird ein Telefonkontakt dokumentiert?
- Nach welcher Frist wird die weitere Lieferanmahnung gesendet?
- Nach welcher Frist erfolgt der Anruf?
- Keine Muss-Frage zu EK-010 offen; Detailausgestaltung des Fehlteilemanagements und der Reservierungsrueckwirkung gehoert zu EK-012 bzw. MW-002/MW-003/MW-004.
- Keine offene Frage mehr zum Storno-Objekt bei FA-/VA-Verschiebung: Es wird kein Beleg storniert, sondern ein Reservierungsposten.

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-15
- Ergebnis Prozess-Gate: bestanden fuer BPMN-Erzeugung
- Ergebnis Regel-Gate: bestanden fuer BPMN-Erzeugung
- Begruendung: Start, Rollen, Systemunterstuetzung, Anmahnlogik, Eskalationspfad, EK-012-Uebergabe bei Ueberfaelligkeit, Massnahmeentscheidung analog EK-008 mit vier bestaetigten Optionen, Umsetzungsverantwortung Einkauf, unmittelbare Rueckwirkung der Massnahmen auf das Fehlteilemanagement und die Reservierungen, Nachverfolgung ueber Fehlteilemanagement und Abgrenzung zu EK-021 bei Fehlteilen sind fachlich ausreichend beschrieben. Fristen, Versandfehler und konkrete Reservierungsaktualisierung bleiben Detailfragen fuer spaeter.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer BPMN bestaetigt
- [x] Regeln je Entscheidung ausreichend erfasst oder bewusst als spaetere Detailfrage markiert
- [x] BPMN-XML erzeugt
