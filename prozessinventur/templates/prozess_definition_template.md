---
id: EK-000
abteilung: Einkauf
prozessname: ""
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-000-...md"
definition_status: nicht_begonnen
regel_status: nicht_begonnen
bpmn_status: nicht_bereit
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: YYYY-MM-DD
---

# <Prozessname> - Prozessdefinition

## Interviewstand
- Status:
- Letzte Interviewfrage:
- Naechste beste Frage:
- Offene Muss-Fragen:

## Kurzdefinition
- Zweck:
- Trigger / Ausloeser:
- Input / benoetigte Eingaben:
- Output / Ergebnis:
- Startpunkt / Start-Event:
- Endpunkt(e) / End-Event(s):
- Ergebnis / fachlicher Output:
- In Scope:
- Out of Scope:

## Verstaendlichkeit fuer externe Leser
- Interne Kuerzel, ERP-Begriffe, Haken/Feldnamen, Zeitraumcodes und
  Sonderlogik erklaert:
- Offene Begriffsklaerungen:
- Pruefhinweis: Ein fachkundiger Dritter muss den Prozess ohne internes
  Boening- oder Navision-Vorwissen verstehen koennen.

## BPMN-Abgrenzung
- Prozessgrenze Start:
- Prozessgrenze Ende:
- Vorprozess(e):
- Folgeprozess(e):
- Externe Pools / Partner:
- Nachrichtenfluesse:

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
|  |  |  |  |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 |  |  |  |  |  | ja |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 |  |  |  |  | ja |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| Datenobjekt |  |  |  |  |  |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 |  |  |  |  |  | ja |

## Prozessregeln
- Prozessregeldatei:
- Regel-IDs:

## Uebergreifende Regeln
- Regel-IDs:

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent |  |  |  |  |
| end_ok | endEvent |  |  |  |  |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
|  |  |  |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Optional: Importierbare BPMN-XML-Notation, falls nicht aus BPMN-MD erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am:
- Werkzeug / Import:
- Import erfolgreich:
- Zeichnungs-PDF enthaelt Trigger/Input/Output:
- Beschreibungs-PDF enthaelt Trigger/Input/Output:
- Zeichnung fachlich geprueft durch:
- Offene Diagrammprobleme:

## Klaerstand

### Echte offene Fragen
- 

### Bereits entschieden oder bewusst abgegrenzt
- 

### Spaetere Regeldatenbank
- 

## Abnahmekriterien
- [ ] Definition fachlich vollstaendig
- [ ] Beschreibung fuer fachkundige Dritte ohne internes Vorwissen verstaendlich
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [ ] BPMN-MD-Notation validiert
- [ ] BPMN-XML erzeugt
- [ ] Zeichnungs-PDF enthaelt Trigger, Input und Output
- [ ] Beschreibungs-PDF enthaelt Trigger, Input und Output
- [ ] BPMN-Zeichnung importiert und geprueft
