---
regeldatei_fuer_prozess: EK-008
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-008-auftragsbestaetigung-pflegen.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-008 - Auftragsbestaetigung pflegen

## Hinweis
Diese Regeldatei enthaelt das Mindestniveau fuer BPMN-Entscheidungen.
Die detaillierte Regeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate auf Basis der bestaetigten Inventur
- Naechste beste Frage: Konkreten Referenzfall einer Auftragsbestaetigung mit Abweichung aufnehmen.
- Offene Muss-Fragen: keine fuer BPMN-Mindestniveau

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-008-001 | start, t1 | AB-Mail des Lieferanten geht ein | AB wird gesichtet und fuer Pflege / Vergleich verwendet | E-Mail, AB | Einkaeuferin AB-Pflege | AB-Daten sind erkennbar | AB ist unvollstaendig oder unlesbar; Detailbehandlung spaeter klaeren | offen | vorlaeufig |
| REG-EK-008-002 | t2, gw1 | AB liegt vor | AB wird gegen offene Bestellung in Navision verglichen | AB, Navision-Bestellung | Einkaeuferin AB-Pflege | Entscheidung: keine relevante Abweichung oder Abweichungspfad | Preis, Menge, Termin oder sonstige Angaben weichen ab | offen | vorlaeufig |
| REG-EK-008-003 | t3, end_ok | AB ist ohne relevante Abweichung | AB-Nummer und zugesagter Liefertermin werden manuell in Navision gepflegt | AB-Nummer, Liefertermin, Bestellung | Einkaeuferin AB-Pflege | AB-Daten stehen in Navision | Medienbruch / Uebertragungsfehler moeglich | offen | vorlaeufig |
| REG-EK-008-004 | gw2, t4 | Preis-, Mengen- oder Terminabweichung betrifft eine Reservierung | Bei Fertigungsauftrag wird der Produktionsleiter informiert; bei Verkaufsauftrag wird der Projektleiter informiert; zusaetzlich wird immer der Einkaeufer informiert | AB, Bestellung, Abweichung, Navision-Reservierung, Auftragsart | Einkaeuferin AB-Pflege | Produktionsleiter oder Projektleiter und Einkaeufer sind informiert | Falsche Auftragsart oder Reservierungswirkung erkannt | offen | vorlaeufig |
| REG-EK-008-005 | gw2, t5 | Preis-, Mengen- oder Terminabweichung ohne betroffene Reservierung liegt vor | Verantwortlicher Einkaeufer wird informiert | AB, Bestellung, Abweichung, Navision-Reservierung | Einkaeuferin AB-Pflege | Einkaeufer kann entscheiden | keine separate Entscheidungsdokumentation ausser Folgeaenderung | offen | vorlaeufig |
| REG-EK-008-006 | t6, gw4 | Einkaeufer ist ueber AB-Abweichung informiert | Einkaeufer entscheidet frei ueber weitere Behandlung | AB, Bestellung, Lieferant, Bedarfssituation | Verantwortlicher Einkaeufer | Entscheidung Anpassung, Storno oder Klaerung | Detailregeln werden spaeter in Regeldatenbank ausgearbeitet | offen | vorlaeufig |
| REG-EK-008-007 | t7, end_adjust | Einkaeufer entscheidet Anpassung | Bestellung wird in Navision angepasst | Bestellung, AB, Entscheidung | Verantwortlicher Einkaeufer | Bestellung ist angepasst | Aenderung ist sichtbare Dokumentation der Entscheidung | offen | vorlaeufig |
| REG-EK-008-008 | t8, end_storno | Einkaeufer entscheidet Storno | Bestellung wird in Navision storniert | Bestellung, AB, Entscheidung | Verantwortlicher Einkaeufer | Bestellung ist storniert | Storno ist sichtbare Dokumentation der Entscheidung | offen | vorlaeufig |
| REG-EK-008-009 | t9, end_clarify | Einkaeufer entscheidet Klaerung | Einkaeufer klaert die Abweichung mit dem Lieferanten | AB, Bestellung, Lieferant | Verantwortlicher Einkaeufer | Klaerung mit Lieferant laeuft | Ergebnis der Klaerung fuehrt spaeter zu Anpassung, Storno oder Fortfuehrung | offen | vorlaeufig |

## Regelinterview-Fragen fuer spaeter
- Welche Mindestangaben machen eine AB pflegbar?
- Wann ist eine Abweichung fuer EK-008 relevant?
- Welche Detailkriterien nutzt der Einkaeufer zur Bewertung von Preis-, Mengen- oder Terminabweichungen?
- Wann wird statt Anpassung eine Stornierung entschieden?
- Wie wird nach einer Lieferantenklaerung weiter verfahren?
