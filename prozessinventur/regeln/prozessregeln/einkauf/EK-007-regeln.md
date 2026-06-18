---
regeldatei_fuer_prozess: EK-007
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-007-sonderbestellung-durchfuehren.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-007 - Sonderbestellung durchfuehren

## Hinweis
Diese Regeldatei enthaelt das Mindestniveau fuer BPMN-Entscheidungen.
Die detaillierte Regeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate auf Basis der bestaetigten Inventur
- Naechste beste Frage: Konkreten Referenzfall einer Sonderbestellung aufnehmen.
- Offene Muss-Fragen: keine fuer BPMN-Mindestniveau

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-007-001 | start, t1 | CWA-Bedarfsmeldung erreicht Einkauf | EK-007 startet erst, wenn die Bedarfsmeldung in CWA vollstaendig genehmigt ist | CWA-Genehmigungsstatus, Bedarfsmeldung | Antragsteller / Freigabestellen / Einkauf | Genehmigter Vorgang wird im Einkauf bearbeitet | Nicht genehmigter Vorgang bleibt vorgelagerter CWA-Kontext | offen | vorlaeufig |
| REG-EK-007-002 | t2, gw1 | Genehmigte CWA-Bedarfsmeldung liegt vor | Einkauf prueft, ob Beschreibung, Menge, ggf. Lieferant, Kostenstelle und Antragsteller fuer eine Bestellung ausreichen | CWA-Bedarfsmeldung | Einkaeuferin Sonderbestellungen | Bedarfsmeldung ist bestellfaehig oder wird abgebrochen | Angaben fehlen oder sind nicht bestellfaehig | offen | vorlaeufig |
| REG-EK-007-003 | gw1, t3, end_clarify | Bedarfsmeldung ist nicht bestellfaehig | CWA-Vorgang wird abgebrochen und beendet; der Artikel muss neu beantragt werden | CWA-Bedarfsmeldung, CWA-Vorgang | Einkaeuferin Sonderbestellungen | Vorgang ist beendet | Keine Nachbearbeitung im selben Vorgang; neuer Antrag erforderlich | offen | vorlaeufig |
| REG-EK-007-004 | t4, gw2, t5 | Lieferant ist unbekannt oder nicht verwendbar | Lieferant wird angelegt und danach fuer die Sonderbestellung verwendet | CWA-Angaben, Navision-Lieferantenstamm | Einkaeuferin Sonderbestellungen | Lieferant ist in Navision angelegt und verwendbar | Bestellung kann erst nach Lieferantenanlage angelegt bzw. fortgesetzt werden | offen | vorlaeufig |
| REG-EK-007-005 | t6 | Bedarfsmeldung ist bestellfaehig und Lieferant verwendbar | Sonderbestellung wird in Navision mit eigener Nummernserie "Sonderxxxx" angelegt | CWA-Bedarfsmeldung, Navision | Einkaeuferin Sonderbestellungen | Sonderbestellung ist in Navision angelegt | kein Artikelstamm erforderlich | offen | vorlaeufig |
| REG-EK-007-006 | t7 | Sonderbestellung wird angelegt | Daten aus CWA werden manuell nach Navision uebertragen | Beschreibung, Menge, Kostenstelle, Antragsteller, Lieferant | Einkaeuferin Sonderbestellungen | Bestelldaten stehen in Navision | Medienbruch und Uebertragungsfehler moeglich | offen | vorlaeufig |
| REG-EK-007-007 | t8 | Sonderbestellung ist angelegt | Einkauf initiiert den Versand der Bestellung an den Lieferanten per Navision-Mailroutine oder als Webbestellung | Navision-Sonderbestellung, Lieferant, ggf. Navision-Mailroutine, ggf. Lieferanten-Webportal | Einkaeuferin Sonderbestellungen | Lieferant erhaelt Bestellung | Auswahlkriterium Mailroutine vs. Webbestellung spaeter vertiefen | offen | vorlaeufig |
| REG-EK-007-008 | t9, end_ok | Sonderbestellung ist versendet | CWA-Workflow wird ueber Beendigungsstatus abgeschlossen bzw. kontrolliert | CWA-Vorgang, versendete Bestellung | Einkaeuferin Sonderbestellungen | CWA-Vorgang ist beendet | Risiko, wenn Beendigungsstatus nicht gepflegt oder kontrolliert wird | offen | vorlaeufig |

## Regelinterview-Fragen fuer spaeter
- Welche Mindestangaben machen eine CWA-Bedarfsmeldung bestellfaehig, sodass sie nicht abgebrochen werden muss?
- Welche Mindestdaten werden fuer die Lieferantenanlage bei Sonderbestellungen benoetigt?
- Wann nutzt der Einkauf die Navision-Mailroutine und wann eine Webbestellung?
- Wer kontrolliert offene CWA-Sonderbestellungen, falls der Beendigungsstatus nicht gesetzt ist?
