---
id: EK-009
abteilung: Einkauf
prozessname: "AB-Anmahnungen versenden"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-009-ab-anmahnungen-versenden.md"
inventur_status: beschrieben
definition_status: ausreichend_fuer_bpmn_gate
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_bestanden
interviewer: ""
fachlicher_owner: "Einkaeuferin (Kollegin 3)"
letzte_aktualisierung: 2026-06-15
---

# AB-Anmahnungen versenden - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle vorstrukturiert und fuer die BPMN-Erzeugung fachlich ausreichend.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Letzte Interviewfrage: Was passiert, wenn ein Lieferant trotz AB-Anmahnung nicht antwortet?
- Bestaetigte Erkenntnis: Die Routine wird manuell durch den Einkauf gestartet. Navision unterstuetzt beim Finden der betroffenen Bestellungen und beim Senden der AB-Anmahnungen.
- Bestaetigte Erkenntnis: Wenn der Lieferant nicht antwortet, bekommt er eine weitere AB-Anmahnung. Letzte Eskalation ist ein Anruf.
- Naechste beste Frage: Sollen die Detailfristen fuer weitere AB-Anmahnung und Anruf spaeter in der Regeldatenbank erfasst werden?
- Offene Muss-Fragen: keine fuer BPMN-Gate

## Kurzdefinition
- Zweck: Lieferanten werden angemahnt, wenn zu einer Bestellung noch kein bestaetigter Liefertermin bzw. keine verwertbare AB-Information vorliegt.
- Startpunkt / Start-Event: Einkaeuferin startet die AB-Anmahnroutine manuell.
- Endpunkt(e) / End-Event(s): AB-Anmahnung ist versendet; weitere AB-Anmahnung ist versendet; Lieferant wurde als letzte Eskalation angerufen; oder keine anmahnfaelligen Bestellungen vorhanden.
- Ergebnis / fachlicher Output: Lieferant erhaelt Mahnung per Mail wegen fehlendem bestaetigten Liefertermin / fehlender AB-Information.
- In Scope: manueller Start durch Einkauf, systemseitige Ermittlung anmahnfaelliger Bestellungen, systemseitig unterstuetzter Versand der AB-Anmahnungen an Lieferanten.
- Out of Scope: Pflege eingehender AB (EK-008), Lieferueberwachung / Lieferanmahnung (EK-010).

## BPMN-Abgrenzung
- Prozessgrenze Start: Einkaeuferin startet die AB-Anmahnroutine manuell.
- Prozessgrenze Ende: AB-Anmahnung ist versendet, weitere AB-Anmahnung ist versendet, letzte Eskalation per Anruf ist erfolgt oder es gibt keine anmahnfaelligen Bestellungen.
- Vorprozess(e): EK-006 Bestellung erzeugen und ausloesen; EK-008 Auftragsbestaetigung pflegen.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen, wenn AB / Liefertermin eingeht; EK-010 Lieferanmahnung nach Terminpflege.
- Externe Pools / Partner: Lieferant als Empfaenger der Mahnung.
- Nachrichtenfluesse: AB-Anmahnung per Mail an Lieferant; telefonischer Anruf beim Lieferanten als letzte Eskalation.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeuferin AB-Anmahnungen | Startet die Routine manuell, verantwortet Ueberwachung und Ergebnis | ja | Kollegin 3 |
| Navision | Unterstuetzt beim Finden anmahnfaelliger Bestellungen und beim Senden der Mahnmail | nein | System, keine eigene BPMN-Lane |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | AB-Anmahnroutine manuell starten | Einkaeuferin AB-Anmahnungen | woechentlicher Pruefanlass / Arbeitsroutine | Routine gestartet | REG-EK-009-001 | nein |
| t2 | Betroffene Bestellungen finden lassen | Einkaeuferin AB-Anmahnungen | offene Bestellungen in Navision | Liste anmahnfaelliger Bestellungen | REG-EK-009-002 | nein |
| t3 | AB-Anmahnungen senden | Einkaeuferin AB-Anmahnungen | anmahnfaellige Bestellung, Lieferant | Mahnmail versendet | REG-EK-009-003 | nein |
| t4 | Weitere AB-Anmahnung senden | Einkaeuferin AB-Anmahnungen | weiter fehlende Antwort / fehlender Termin | weitere Mahnmail versendet | REG-EK-009-004 | nein |
| t5 | Lieferant anrufen | Einkaeuferin AB-Anmahnungen | weiter fehlende Antwort nach weiterer AB-Anmahnung | Lieferant telefonisch eskaliert | REG-EK-009-005 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Gibt es anmahnfaellige Bestellungen? | Einkaeuferin AB-Anmahnungen | REG-EK-009-002 | ja -> Mahnmail versenden; nein -> Prozess endet ohne Versand | nein |
| gw2 | Antwortet Lieferant nach AB-Anmahnung? | Einkaeuferin AB-Anmahnungen | REG-EK-009-004 | ja -> EK-008 AB pflegen; nein -> weitere AB-Anmahnung senden | nein |
| gw3 | Antwortet Lieferant nach weiterer AB-Anmahnung? | Einkaeuferin AB-Anmahnungen | REG-EK-009-005 | ja -> EK-008 AB pflegen; nein -> Lieferant anrufen | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision | AB-Ueberwachung, offene Bestellungen, Lieferterminstatus, Unterstuetzung beim Mailversand | Einkauf | Einkauf / Lieferant | ja |
| Datenobjekt | Bestellung ohne bestaetigten Liefertermin | Grundlage fuer AB-Anmahnung | Navision | Navision-Routine / Einkauf | ja |
| Nachricht | AB-Mahnung | Mahnung wegen fehlendem bestaetigten Liefertermin / fehlender AB-Information | Navision / Einkauf | Lieferant | ja |
| Nachricht | Anruf beim Lieferanten | Letzte Eskalation bei ausbleibender Antwort | Einkauf | Lieferant | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Anmahnfaellige Bestellung vorhanden | Routine findet Bestellung ohne bestaetigten Liefertermin | Mahnmail versenden | Lieferant wurde angemahnt | REG-EK-009-002, REG-EK-009-003 | nein |
| var2 | Keine anmahnfaellige Bestellung vorhanden | Routine findet keine passenden Bestellungen | kein Mailversand | Prozess ohne Versand beendet | REG-EK-009-002 | nein |
| ex1 | Lieferant antwortet nach erster AB-Anmahnung nicht | Mahnung fuehrt nicht zu AB / Termin | weitere AB-Anmahnung senden | Lieferant erneut angemahnt | REG-EK-009-004 | nein |
| ex2 | Lieferant antwortet auch nach weiterer AB-Anmahnung nicht | Weitere Mahnung fuehrt nicht zu AB / Termin | Lieferant anrufen | Letzte Eskalation erfolgt | REG-EK-009-005 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-009-regeln.md`
- Regel-IDs: REG-EK-009-001, REG-EK-009-002, REG-EK-009-003, REG-EK-009-004, REG-EK-009-005

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | AB-Anmahnung pruefen | Einkaeuferin AB-Anmahnungen | REG-EK-009-001 | Einkauf startet die Routine manuell |
| t1 | userTask | AB-Anmahnroutine manuell starten | Einkaeuferin AB-Anmahnungen | REG-EK-009-001 | Einkaeuferin stoesst die Routine an |
| t2 | serviceTask | Betroffene Bestellungen finden | Einkaeuferin AB-Anmahnungen | REG-EK-009-002 | Navision unterstuetzt beim Finden anmahnfaelliger Bestellungen |
| gw1 | exclusiveGateway | Anmahnfaellige Bestellungen vorhanden? | Einkaeuferin AB-Anmahnungen | REG-EK-009-002 | Entscheidung, ob Mails versendet werden |
| t3 | sendTask | AB-Anmahnungen senden | Einkaeuferin AB-Anmahnungen | REG-EK-009-003 | Einkauf initiiert den Versand; Navision unterstuetzt beim Senden |
| gw2 | exclusiveGateway | Lieferant antwortet? | Einkaeuferin AB-Anmahnungen | REG-EK-009-004 | Entscheidung nach erster AB-Anmahnung |
| t4 | sendTask | Weitere AB-Anmahnung senden | Einkaeuferin AB-Anmahnungen | REG-EK-009-004 | Lieferant erhaelt weitere AB-Anmahnung |
| gw3 | exclusiveGateway | Lieferant antwortet nach weiterer Anmahnung? | Einkaeuferin AB-Anmahnungen | REG-EK-009-005 | Entscheidung vor letzter Eskalation |
| t5 | userTask | Lieferant anrufen | Einkaeuferin AB-Anmahnungen | REG-EK-009-005 | Letzte Eskalation per Telefon |
| end_follow1 | endEvent | AB / Termin eingegangen | Einkaeuferin AB-Anmahnungen | REG-EK-009-004 | Folgeprozess EK-008 |
| end_follow2 | endEvent | AB / Termin eingegangen | Einkaeuferin AB-Anmahnungen | REG-EK-009-005 | Folgeprozess EK-008 |
| end_call | endEvent | Lieferant angerufen | Einkaeuferin AB-Anmahnungen | REG-EK-009-005 | Letzte Eskalation erfolgt |
| end_none | endEvent | Keine AB-Mahnung erforderlich | Einkaeuferin AB-Anmahnungen | REG-EK-009-002 | Keine anmahnfaellige Bestellung vorhanden |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | gw1 |  |  |
| f4 | gw1 | t3 | ja | anmahnfaellige Bestellung vorhanden |
| f5 | t3 | gw2 |  |  |
| f6 | gw1 | end_none | nein | keine anmahnfaellige Bestellung vorhanden |
| f7 | gw2 | end_follow1 | ja | AB / Termin geht ein |
| f8 | gw2 | t4 | nein | Lieferant antwortet nicht |
| f9 | t4 | gw3 |  |  |
| f10 | gw3 | end_follow2 | ja | AB / Termin geht ein |
| f11 | gw3 | t5 | nein | Lieferant antwortet weiter nicht |
| f12 | t5 | end_call |  |  |

## Zeichnungspruefung
- Modell-XML erzeugt am: 2026-06-15
- Layout-XML erzeugt am: 2026-06-15
- PDF-Zeichnung erzeugt am: 2026-06-15
- Beschreibungs-PDF erzeugt am: 2026-06-15
- Projektvalidierung Modell-XML: bestanden
- Projektvalidierung Layout-XML: bestanden
- Optikpruefung: bestanden, 10.0/10, Gate 9.5 erreicht
- Visuelle Ausgabepruefung: SVG-Vorschau sichtbar geprueft; PDF-Zeichnung erzeugt
- Toolimport: nicht durchgefuehrt, `bpmn-moddle` in aktueller Umgebung nicht installiert

## Offene Fragen
- Wer kontrolliert das Ergebnis der Routine bzw. Mailversandfehler?
- Nach welcher Frist wird die weitere AB-Anmahnung gesendet?
- Nach welcher Frist erfolgt der Anruf?

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-15
- Ergebnis Prozess-Gate: bestanden fuer BPMN-Erzeugung
- Ergebnis Regel-Gate: bestanden fuer BPMN-Erzeugung
- Begruendung: Startausloeser, Rollen, Systemunterstuetzung, Entscheidung bei betroffenen Bestellungen und Eskalationspfad sind fachlich ausreichend beschrieben. Fristen bleiben Detailregeln fuer spaeter.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer BPMN bestaetigt
- [x] Regeln je Entscheidung ausreichend erfasst oder bewusst als spaetere Detailfrage markiert
- [x] BPMN-XML erzeugt
- [x] Layout-XML erzeugt
- [x] PDF-Zeichnung erzeugt
- [x] Beschreibungs-PDF erzeugt
