---
id: EK-023
abteilung: Einkauf
prozessname: "Teillieferung vorab abrufen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-023-teillieferung-abrufen.md"
inventur_status: beschrieben
definition_status: inventur_geschaerft
regel_status: abgrenzung_dokumentiert
bpmn_status: nicht_bereit
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-15
---

# Teillieferung vorab abrufen - Prozessdefinition

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Prozessdefinitionsinterview angelegt und wurde gegen EK-021, EK-006 und EK-012 abgegrenzt.
Sie ist noch nicht BPMN-bereit, weil Start, Ende, Detailentscheidungen, Kosten-/Freigabelogik und Ausnahmen fuer eine Zeichnung noch nicht ausreichend modelliert sind.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-023-teillieferung-abrufen.md`.

## Interviewstand
- Status: Inventurstand geschaerft, nicht BPMN-bereit
- Letzte Interviewfrage: Wann ist eine separate Vorabbestellung sinnvoller als ein Split der bestehenden Bestellung?
- Naechste beste Frage: Entstehen Mehrkosten durch Teillieferung, Split oder separate Vorabbestellung, und wer traegt bzw. genehmigt sie?
- Geklaerte Abgrenzung: Zuerst wird in der Regel versucht, die Gesamtmenge vorzuziehen (EK-021). Wenn nur eine Teilmenge frueher lieferbar ist, wird die Bestellung gesplittet. Wenn eine kleine Fehlmenge separat vorab beschafft wird, ist EK-006 der Folgeprozess fuer die Bestellausloesung. Wenn weder Vorziehung noch Teilmenge moeglich ist, geht die Rueckmeldung in EK-012.
- Geklaerte Entscheidungslogik: Eine separate Vorabbestellung statt Split der bestehenden Bestellung wird gewaehlt, wenn sie moeglich und fachlich sinnvoll ist.
- Offene Muss-Fragen fuer BPMN: eindeutiger Start, Endzustand, Kosten-/Freigabelogik, genaue AB-Pflege, Ausnahmen, BPMN-Flows

## Kurzdefinition
- Zweck: Bei Fehlteilen wird eine Teilmenge frueher verfuegbar gemacht, wenn eine vollstaendige Vorziehung der bestehenden Lieferung nicht moeglich ist oder eine kleine Vorabmenge separat beschafft werden muss.
- Startpunkt / Start-Event: Fehlteilbedarf oder Fehlteile-Meeting zeigt, dass eine Teilmenge frueher benoetigt wird; genauer BPMN-Start noch zu schaerfen.
- Endpunkt(e) / End-Event(s): Teilmenge ist vorgezogen, Bestellung ist gesplittet, separate Vorabbestellung ist angestossen oder Rueckmeldung geht an EK-012.
- Ergebnis / fachlicher Output: Vorgezogener Liefertermin fuer Teilmenge, gesplittete Bestellung oder separate Vorabbestellung; ggf. neue oder geaenderte AB.
- In Scope: Teilmenge klaeren, Lieferant kontaktieren, Split der Bestellung, separate kleine Vorabmenge anstossen, Rueckmeldung in Fehlteilemanagement.
- Out of Scope: Vollstaendige Terminvorziehung der Gesamtmenge (EK-021); normale Erstbestellung ohne Fehlteil-/Teilmengebezug (EK-006).

## BPMN-Abgrenzung
- Prozessgrenze Start: Fehlteilbedarf mit dringender Teilmenge wird erkannt und eine vollstaendige Vorziehung ist nicht ausreichend oder nicht moeglich.
- Prozessgrenze Ende: Teilmenge ist als Teillieferung vereinbart, separate Vorabbestellung ist angestossen oder Unmoeglichkeit wurde an EK-012 zurueckgemeldet.
- Vorprozess(e): EK-012 Fehlteileliste / Fehlteile-Meeting; EK-021 Liefertermin vorziehen, wenn Gesamtmenge zuerst angefragt wurde; ggf. EK-010 bei Fehlteil-/Lieferterminproblem.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-006 Bestellung erzeugen und ausloesen bei separater Vorabbestellung; EK-012 bei nicht moeglicher Teilmenge.
- Externe Pools / Partner: Lieferant als Klaerungs- und Bestaetigungspartner.
- Nachrichtenfluesse: Anfrage an Lieferant zu Teilmenge / frueherem Termin; Rueckmeldung Lieferant; neue oder geaenderte AB.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Klaert Teilmenge mit Lieferant, entscheidet Split oder separate Vorabbestellung und pflegt Navision | ja | Einkauf bleibt fuer Versorgung verantwortlich |
| Lieferant | Meldet, ob Gesamtmenge oder Teilmenge frueher lieferbar ist und bestaetigt ggf. neue Termine | nein | externe Kommunikation |
| Fehlteilemanagement | Liefert Dringlichkeit / benoetigte Teilmenge und erhaelt Rueckmeldung, wenn nichts moeglich ist | nein | EK-012 |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Fehlteilbedarf und benoetigte Teilmenge pruefen | Einkaeufer | Fehlteileliste, bestehende Bestellung, benoetigte Teilmenge | Entscheidungsvorbereitung | REG-EK-023-001 | ja |
| t2 | Vollstaendige Terminvorziehung pruefen | Einkaeufer | bestehende Bestellung, Liefertermin, Rueckmeldung Lieferant | Entscheidung Gesamtmenge vorziehen moeglich? | REG-EK-023-002 | ja |
| t3 | Teilmenge mit Lieferant klaeren | Einkaeufer | benoetigte Teilmenge, Lieferantenrueckmeldung | lieferbare Teilmenge / Termin | REG-EK-023-003 | ja |
| t4 | Bestellung splitten oder Teiltermin pflegen | Einkaeufer | bestaetigte Teilmenge und Restmenge | Bestellung / Bestellzeile angepasst | REG-EK-023-004 | ja |
| t5 | Separate Vorabbestellung ueber EK-006 anstossen | Einkaeufer | kleine dringend benoetigte Menge, Moeglichkeit und Sinnhaftigkeit bestaetigt | Bestellausloesung in EK-006 | REG-EK-023-005 | ja |
| t6 | Rueckmeldung an Fehlteilemanagement geben | Einkaeufer | Lieferant kann weder vorziehen noch Teilmenge liefern | EK-012 aktualisiert | REG-EK-023-006 | ja |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Gesamtmenge vorziehbar? | Einkaeufer | REG-EK-023-002 | ja -> EK-021 / Terminvorziehung; nein -> Teilmenge klaeren | ja |
| gw2 | Teilmenge frueher lieferbar? | Einkaeufer | REG-EK-023-003 | ja -> Bestellung splitten; nein -> separate Vorabbestellung pruefen | ja |
| gw3 | Kleine Vorabmenge separat bestellen? | Einkaeufer | REG-EK-023-005 | ja, wenn moeglich und sinnvoll -> EK-006; nein -> Rueckmeldung EK-012 | ja |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| Datenobjekt | Fehlteil / benoetigte Teilmenge | Ausloeser und Mengengrundlage | EK-012 | Einkauf / Lieferant | ja |
| System | Navision Bestellung | Split / Teiltermin / Bestellzeile pflegen | Einkauf | Einkauf / Folgeprozesse | ja |
| Nachricht | Lieferantenrueckmeldung | Information, ob Gesamtmenge, Teilmenge oder keine Vorziehung moeglich ist | Lieferant | Einkauf | ja |
| Nachricht | neue oder geaenderte AB | Folgebeleg fuer Teiltermin oder geaenderte Lieferung | Lieferant | EK-008 | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Gesamtmenge kann vorgezogen werden | Lieferant kann komplett frueher liefern | Uebergabe an EK-021 | vorgezogener Liefertermin | REG-EK-023-002 | nein |
| var2 | Nur Teilmenge kann vorgezogen werden | Lieferant kann Teilmenge frueher liefern | Bestellung splitten / Teiltermin pflegen | Teilmenge frueher verfuegbar | REG-EK-023-003, REG-EK-023-004 | ja |
| var3 | Kleine Vorabmenge separat beschaffen | kleine Fehlmenge ist dringend und separate Beschaffung ist moeglich und sinnvoll | EK-006 Bestellausloesung | separate Vorabbestellung angestossen | REG-EK-023-005 | ja |
| ex1 | Keine Vorziehung und keine Teilmenge moeglich | Lieferant kann weder Gesamtmenge noch Teilmenge frueher liefern | Rueckmeldung an EK-012 | Fehlteilemanagement muss Massnahme neu bewerten | REG-EK-023-006 | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-023-regeln.md`
- Regel-IDs: REG-EK-023-001, REG-EK-023-002, REG-EK-023-003, REG-EK-023-004, REG-EK-023-005, REG-EK-023-006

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
- Entstehen Mehrkosten durch Teillieferung, Split oder separate Vorabbestellung, und wer traegt bzw. genehmigt sie?
- Wie wird die geaenderte oder neue AB konkret nachgehalten?
- Nach welchen Kriterien wird `sinnvoll` bei separater Vorabbestellung bewertet?
- Keine offene Frage zur Grundentscheidung Split versus separate Vorabbestellung: separate Vorabbestellung wird gewaehlt, wenn sie moeglich und sinnvoll ist.
- Keine offene Frage zur Grundabgrenzung: Gesamtmenge vorziehen gehoert zu EK-021; separate Vorabbestellung laeuft ueber EK-006; nicht moegliche Teilmenge wird an EK-012 zurueckgemeldet.

## Abnahmekriterien
- [ ] Definition fachlich vollstaendig
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [ ] BPMN-MD-Notation validiert
- [ ] BPMN-XML erzeugt
- [ ] BPMN-Zeichnung importiert und geprueft
