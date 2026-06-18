---
id: MW-002
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
prozessname: "Reservierungen manuell verwalten und anlegen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/MW-002-reservierungen-manuell-verwalten.md"
inventur_status: beschrieben
definition_status: nicht_begonnen
regel_status: nicht_begonnen
bpmn_status: nicht_bereit
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-13
---

# Reservierungen manuell verwalten und anlegen - Prozessdefinition

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Prozessdefinitionsinterview angelegt.
Sie ist fachlich noch nicht definiert und noch nicht BPMN-bereit.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/MW-002-reservierungen-manuell-verwalten.md`.

## Interviewstand
- Status: nicht begonnen
- Letzte Interviewfrage: noch keine
- Naechste beste Frage: Was ist fuer `Reservierungen manuell verwalten und anlegen` der eindeutige fachliche Startpunkt und der eindeutige fachliche Endzustand?
- Offene Muss-Fragen: Start, Ende, Lanes, Aktivitaeten, Gateways, Regeln, Ausnahmen, BPMN-Flows

## Kurzdefinition
- Zweck: aus Inventurquelle uebernehmen und im Interview schaerfen
- Startpunkt / Start-Event: offen
- Endpunkt(e) / End-Event(s): offen
- Ergebnis / fachlicher Output: offen
- In Scope: offen
- Out of Scope: offen

## BPMN-Abgrenzung
- Prozessgrenze Start: offen
- Prozessgrenze Ende: offen
- Vorprozess(e): offen
- Folgeprozess(e): offen
- Externe Pools / Partner: offen
- Nachrichtenfluesse: offen

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| offen | offen | offen | im Interview klaeren |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | offen | offen | offen | offen |  | ja |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | offen | offen |  | offen | ja |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| offen | offen | offen | offen | offen | offen |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 | offen | offen | offen | offen |  | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/MW-002-regeln.md`
- Regel-IDs: offen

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
- Welche Rollen/Lanes muessen sichtbar sein?
- Welche Entscheidungen brauchen eigene Gateways?
- Welche fachlichen Regeln muessen als Regel-ID dokumentiert werden?
- Welche Ausnahmen oder Eskalationen muessen als BPMN-Pfad modelliert werden?

## Abnahmekriterien
- [ ] Definition fachlich vollstaendig
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [ ] BPMN-MD-Notation validiert
- [ ] BPMN-XML erzeugt
- [ ] BPMN-Zeichnung importiert und geprueft
