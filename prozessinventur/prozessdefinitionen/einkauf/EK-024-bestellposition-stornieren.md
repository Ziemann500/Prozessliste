---
id: EK-024
abteilung: Einkauf
prozessname: "Bestellposition stornieren"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-024-bestellposition-stornieren.md"
inventur_status: beschrieben
definition_status: inventur_geschaerft
regel_status: abgrenzung_dokumentiert
bpmn_status: nicht_bereit
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-10
---

# Bestellposition stornieren - Prozessdefinition

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Prozessdefinitionsinterview angelegt und wurde fuer die Konsistenz zur EK-012-Reservierungspostenlogik fachlich abgegrenzt.
Sie ist noch nicht BPMN-bereit, weil Start, Ende, Lanes und Entscheidungslogik fuer eine Zeichnung noch nicht ausreichend modelliert sind.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-024-bestellposition-stornieren.md`.

## Interviewstand
- Status: Inventurstand geschaerft, nicht BPMN-bereit
- Letzte Interviewfrage: Wie ist EK-024 gegen den Reservierungsposten-Storno aus EK-012/MW abzugrenzen?
- Naechste beste Frage: Was ist fuer `Bestellposition stornieren` der eindeutige fachliche Startpunkt und der eindeutige fachliche Endzustand?
- Geklaerte Abgrenzung: EK-024 storniert eine Bestellposition in Navision; der Storno eines Reservierungspostens bei FA-/VA-Verschiebung gehoert nicht zu EK-024, sondern zu EK-012/MW-002/MW-004.
- Offene Muss-Fragen fuer BPMN: Start, Ende, Lanes, Aktivitaeten, Gateways, Regeln, Ausnahmen, BPMN-Flows

## Kurzdefinition
- Zweck: Eine bereits ausgeloeste Bestellposition wird storniert, wenn sie nicht mehr benoetigt wird oder nicht sinnvoll weitergefuehrt werden kann.
- Startpunkt / Start-Event: Stornobedarf fuer eine bestehende Bestellung / Bestellposition entsteht; genauer BPMN-Start noch zu schaerfen.
- Endpunkt(e) / End-Event(s): Bestellposition ist in Navision storniert und der Lieferant ist informiert; ggf. ist eine Neubestellung oder weitere Klaerung angestossen.
- Ergebnis / fachlicher Output: Stornierte Bestellposition in Navision; Lieferant ueber Storno informiert; ggf. Ersatzbedarf an Folgeprozess uebergeben.
- In Scope: Entscheidung durch Einkaeufer, Stornierung der Bestellposition in Navision, Kommunikation mit Lieferant, ggf. Anstoss einer Neubestellung.
- Out of Scope: Storno eines Reservierungspostens bei Fertigungsauftrags- oder Verkaufsauftragsverschiebung; dieser Pfad gehoert zu EK-012/MW-002/MW-004. Rahmenbestellung-Storno mit eigener Stornologik gehoert zu EK-017.

## BPMN-Abgrenzung
- Prozessgrenze Start: Stornobedarf fuer eine bestehende Bestellposition wird erkannt.
- Prozessgrenze Ende: Bestellposition ist storniert und Lieferant informiert; bei weiter bestehendem Bedarf ist EK-006 Neubestellung oder weitere Klaerung angestossen.
- Vorprozess(e): Bedarf entfaellt; Fertigungsauftrag oder Kundenauftrag wird geaendert/storniert; Projekt aendert sich; AB-Abweichung aus EK-008; Massnahme aus EK-010/EK-012 Storno/Neubestellung.
- Folgeprozess(e): EK-006 Neubestellung bei anderem Lieferanten; EK-012 Fehlteileklaerung, wenn Storno Ersatzbedarf oder Reservierungswirkung ausloest; Lieferantenklaerung bei nicht akzeptiertem Storno.
- Externe Pools / Partner: Lieferant als Stornoempfaenger / Klaerungspartner.
- Nachrichtenfluesse: Stornomitteilung an Lieferant; ggf. Rueckmeldung Lieferant zu Stornoannahme oder Stornokosten.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Entscheidet ueber Storno, storniert Bestellposition in Navision und informiert Lieferant | ja | Abgrenzung: storniert Bestellposition, nicht Reservierungsposten |
| Lieferant | Erhaelt Stornomitteilung und bestaetigt bzw. widerspricht ggf. | nein | externe Kommunikation |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Stornobedarf pruefen | Einkaeufer | bestehende Bestellung / Bestellposition, Stornogrund | Entscheidungsvorbereitung | REG-EK-024-001 | ja |
| t2 | Storno entscheiden | Einkaeufer | Stornobedarf, Bedarfslage, Lieferantensituation | Entscheidung Storno ja/nein | REG-EK-024-002 | ja |
| t3 | Bestellposition in Navision stornieren | Einkaeufer | Entscheidung Storno | Bestellposition storniert | REG-EK-024-003 | ja |
| t4 | Lieferant informieren | Einkaeufer | stornierte Bestellposition | Lieferant ist informiert | REG-EK-024-004 | ja |
| t5 | Neubestellung oder Klaerung anstossen | Einkaeufer | Ersatzbedarf oder unklarer Stornofall | Folgeprozess angestossen | REG-EK-024-005 | ja |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Wird die Bestellposition storniert? | Einkaeufer | REG-EK-024-002 | ja -> Bestellposition stornieren; nein -> Prozess endet oder Klaerung | ja |
| gw2 | Besteht Ersatzbedarf oder Klaerungsbedarf? | Einkaeufer | REG-EK-024-005 | ja -> Neubestellung/Klaerung anstossen; nein -> Ende | ja |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision | Bestellposition stornieren und Status sichtbar machen | Einkauf | Einkauf / Folgeprozesse | ja |
| Datenobjekt | Bestellposition | Storno-Objekt in EK-024 | Navision | Einkauf / Lieferant | ja |
| Datenobjekt | Reservierungsposten | Abgrenzung: kein Storno-Objekt in EK-024 | Navision / MW | EK-012/MW-002/MW-004 | ja |
| Nachricht | Stornomitteilung | Information an Lieferant | Einkauf | Lieferant | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Bedarf entfaellt vollstaendig | Bedarf wird nicht mehr benoetigt | Bestellposition stornieren und Lieferant informieren | Bestellposition storniert | REG-EK-024-002, REG-EK-024-003, REG-EK-024-004 | ja |
| var2 | Weiterhin Bedarf, aber anderer Lieferant sinnvoll | Lieferant kann nicht liefern oder AB/Lieferlage weicht wesentlich ab | Bestellposition stornieren und Neubestellung anstossen | Storno plus Folgeprozess EK-006 | REG-EK-024-005 | ja |
| ex1 | Storno nicht akzeptiert oder Stornokosten entstehen | Lieferant widerspricht oder meldet Kosten | Klaerung mit Lieferant / Entscheidung durch Einkauf | Klaerfall offen | REG-EK-024-005 | ja |
| ex2 | Reservierungsposten muss storniert werden | FA-/VA-Verschiebung meldet Reservierungsposten vorhanden | Kein EK-024-Pfad; Uebergabe an EK-012/MW-002/MW-004 | Reservierungsposten-Storno ausserhalb EK-024 |  | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-024-regeln.md`
- Regel-IDs: REG-EK-024-001, REG-EK-024-002, REG-EK-024-003, REG-EK-024-004, REG-EK-024-005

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
- Keine offene Frage zur Abgrenzung Reservierungsposten: EK-024 storniert Bestellpositionen; Reservierungsposten-Storno gehoert zu EK-012/MW-002/MW-004.

## Abnahmekriterien
- [ ] Definition fachlich vollstaendig
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [ ] BPMN-MD-Notation validiert
- [ ] BPMN-XML erzeugt
- [ ] BPMN-Zeichnung importiert und geprueft
