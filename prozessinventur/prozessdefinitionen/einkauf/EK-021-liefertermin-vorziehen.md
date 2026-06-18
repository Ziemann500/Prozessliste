---
id: EK-021
abteilung: Einkauf
prozessname: "Liefertermin vorziehen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-021-liefertermin-vorziehen.md"
inventur_status: beschrieben
definition_status: inventur_geschaerft
regel_status: abgrenzung_dokumentiert
bpmn_status: nicht_bereit
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-15
---

# Liefertermin vorziehen - Prozessdefinition

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Prozessdefinitionsinterview angelegt und wurde gegen EK-010, EK-012 und EK-023 abgegrenzt.
Sie ist noch nicht BPMN-bereit, weil Fallback-Pfade und Endzustaende noch nicht ausreichend modelliert sind.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-021-liefertermin-vorziehen.md`.

## Interviewstand
- Status: Inventurstand geschaerft, nicht BPMN-bereit
- Letzte Interviewfrage: Wird eine neue AB immer aktiv angefordert oder nur nachgehalten, wenn der Lieferant sie sendet?
- Naechste beste Frage: Nach welchen Detailkriterien gilt Materialbeschaffung im Fehlteilemanagement als nicht moeglich?
- Geklaerte Abgrenzung: EK-021 ist die vollstaendige Terminvorziehung einer bestehenden Bestellung. Wenn nur eine Teilmenge frueher verfuegbar ist, geht der Pfad zu EK-023. Wenn der Lieferant nicht vorziehen kann, wird EK-012 Fehlteilemanagement aktualisiert.
- Geklaerte Dokumentationslogik: Der zugesagte neue Termin wird in die Bestellung eingetragen.
- Geklaerte AB-Logik: Wenn der Lieferant den neuen Termin muendlich zusagt, wird keine AB aktiv angefordert.
- Geklaerte Rueckmeldung an EK-012: Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin; im Fehlteilemanagement muessen Massnahmen ergriffen werden.
- Geklaerte Massnahmenprioritaet in EK-012: Material beschaffen, wo immer moeglich; erst wenn das nicht moeglich ist, Termine verschieben. Bei Fertigung zuerst Produktion und in der Folge Vertrieb oder Projektierung; bei Handelsware direkt Verkaufsauftrag.
- Geklaerte Rolle: Fehlteileliste erzeugen und Termine vorziehen werden von der Einkaeuferin durchgefuehrt.
- Offene Muss-Fragen fuer BPMN: Detailkriterien fuer nicht moegliche Materialbeschaffung, Fallback-Endzustaende, BPMN-Flows

## Kurzdefinition
- Zweck: Ein bereits bestaetigter Liefertermin wird beim Lieferanten frueher angefragt, damit ein Fehlteil oder kritischer Bedarf rechtzeitig versorgt werden kann.
- Startpunkt / Start-Event: Fehlteilemanagement oder akuter Fehlteilbedarf zeigt, dass eine bestehende Bestellung zu spaet kommt.
- Endpunkt(e) / End-Event(s): Neuer Termin ist in der Bestellung eingetragen; bei muendlicher Zusage wird keine AB aktiv angefordert, sonst wird ggf. eine AB ueber EK-008 nachgehalten; alternativ gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen.
- Ergebnis / fachlicher Output: Vorgezogener Liefertermin, neue bzw. geaenderte AB oder Rueckmeldung, dass Vorziehung nicht moeglich ist.
- In Scope: Lieferant kontaktieren, Vorziehbarkeit pruefen, neuen Termin abstimmen, neuen Termin in Bestellung eintragen, AB-Bedarf pruefen.
- Out of Scope: Teillieferung / Split einer Teilmenge (EK-023); separate Ersatz- oder Vorabbestellung (EK-006); Massnahmenbewertung im Fehlteilemanagement (EK-012).

## BPMN-Abgrenzung
- Prozessgrenze Start: Bestehende Bestellung hat einen zu spaeten Liefertermin fuer einen kritischen Bedarf.
- Prozessgrenze Ende: Neuer Termin ist in der Bestellung eingetragen; bei muendlicher Zusage wird keine AB angefordert, sonst ist ggf. AB-Nachverfolgung angestossen; alternativ gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen.
- Vorprozess(e): EK-012 Fehlteileliste / Fehlteile-Meeting; EK-010 bei Fehlteil, der noch nicht ueberfaellig ist; EK-023, wenn zuerst Gesamtmenge angefragt wird.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-023 Teillieferung vorab abrufen, wenn nur Teilmenge frueher moeglich ist; EK-012 bei nicht moeglicher Vorziehung.
- Externe Pools / Partner: Lieferant als Klaerungs- und Bestaetigungspartner.
- Nachrichtenfluesse: Anfrage an Lieferant; Lieferantenrueckmeldung; ggf. neue oder geaenderte AB.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeuferin | Klaert Vorziehung mit Lieferant, traegt neuen Termin in die Bestellung ein und prueft AB-Bedarf | ja | Einkauf bleibt fuer Versorgung verantwortlich |
| Lieferant | Prueft Vorziehung und meldet neuen Termin oder Nicht-Machbarkeit | nein | externe Kommunikation |
| Fehlteilemanagement | Liefert Dringlichkeit und erhaelt Rueckmeldung bei Nicht-Machbarkeit | nein | EK-012 |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Bedarf fuer Vorziehung pruefen | Einkaeuferin | Fehlteillage, bestehende Bestellung, aktueller Liefertermin | Entscheidungsvorbereitung | REG-EK-021-001 | ja |
| t2 | Lieferant wegen frueherem Termin kontaktieren | Einkaeuferin | Bestellung, Artikel, Menge, aktueller Liefertermin, Bedarfstermin | Anfrage an Lieferant | REG-EK-021-002 | ja |
| t3 | Lieferantenrueckmeldung bewerten | Einkaeuferin | Rueckmeldung Lieferant | Entscheidung Gesamtmenge vorziehbar / Teilmenge / nicht moeglich | REG-EK-021-003 | ja |
| t4 | Neuen Termin in Bestellung eintragen | Einkaeuferin | zugesagter frueherer Termin | neuer Termin in Bestellung eingetragen | REG-EK-021-004 | nein |
| t5 | AB-Bedarf pruefen | Einkaeuferin | zugesagter Termin, geaenderte Bestellung, Zusageform | AB wird nicht angefordert bei muendlicher Zusage oder EK-008-Nachverfolgung gestartet | REG-EK-021-005 | nein |
| t6 | Rueckmeldung an EK-012 oder EK-023 geben | Einkaeuferin | Vorziehung nicht moeglich oder nur Teilmenge moeglich | bei Teilmenge EK-023 angestossen; bei keiner Vorziehung EK-012-Massnahmenbedarf ausgeloest | REG-EK-021-006 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Gesamtmenge frueher lieferbar? | Einkaeuferin | REG-EK-021-003 | ja -> Termin pflegen; nein, nur Teilmenge -> EK-023; nein -> EK-012 | ja |
| gw2 | Zusage nur muendlich? | Einkaeuferin | REG-EK-021-005 | ja -> keine AB anfordern; nein -> AB ueber EK-008 nachhalten | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| Datenobjekt | Bestehende Bestellung | Grundlage fuer Terminvorziehung | Navision | Einkauf / Lieferant | ja |
| Datenobjekt | Bedarfstermin / Fehlteillage | Grund fuer Vorziehung | EK-012 / Bedarfstraeger | Einkauf | ja |
| Nachricht | Lieferantenrueckmeldung | zeigt, ob Gesamtmenge frueher, Teilmenge frueher oder keine Vorziehung moeglich ist | Lieferant | Einkauf | ja |
| Nachricht | neue oder geaenderte AB | bestaetigt neuen Termin | Lieferant | EK-008 | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Gesamtmenge kann vorgezogen werden | Lieferant sagt frueheren Termin fuer Gesamtmenge zu | neuen Termin in Bestellung eintragen; bei muendlicher Zusage keine AB anfordern | Liefertermin vorgezogen | REG-EK-021-003, REG-EK-021-004, REG-EK-021-005 | nein |
| var2 | Nur Teilmenge kann frueher geliefert werden | Lieferant kann Gesamtmenge nicht vorziehen, aber Teilmenge anbieten | Uebergabe an EK-023 | Teilmengenpfad gestartet | REG-EK-021-003, REG-EK-021-006 | nein |
| ex1 | Vorziehung nicht moeglich | Lieferant kann weder Gesamtmenge noch Teilmenge frueher liefern | Rueckmeldung an EK-012: kein neuer Termin, Massnahmen erforderlich | Fehlteilemanagement muss Massnahmen ergreifen | REG-EK-021-006 | nein |
| ex2 | Lieferant verlangt erneuten Bestellversand | Lieferant braucht geaenderte Bestellung erneut | Bestellung erneut versenden | Lieferant hat geaenderte Bestellung | REG-EK-021-005 | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-021-regeln.md`
- Regel-IDs: REG-EK-021-001, REG-EK-021-002, REG-EK-021-003, REG-EK-021-004, REG-EK-021-005, REG-EK-021-006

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
- Keine offene Frage zur Dokumentation der Zusage: Der neue Termin wird in die Bestellung eingetragen.
- Keine offene Frage zur muendlichen Zusage: Wenn der Lieferant muendlich zusagt, wird keine AB aktiv angefordert.
- Wann muss die Bestellung erneut an den Lieferanten gesendet werden?
- Keine offene Frage zur Rueckmeldung an EK-012 bei Nicht-Machbarkeit: Es gibt keinen neuen Termin; EK-012 muss Massnahmen ergreifen.
- Keine offene Frage zur Grundabgrenzung: Gesamtmenge vorziehen gehoert zu EK-021; Teilmenge/Split gehoert zu EK-023; Nicht-Machbarkeit geht an EK-012.

## Abnahmekriterien
- [ ] Definition fachlich vollstaendig
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [ ] BPMN-MD-Notation validiert
- [ ] BPMN-XML erzeugt
- [ ] BPMN-Zeichnung importiert und geprueft
