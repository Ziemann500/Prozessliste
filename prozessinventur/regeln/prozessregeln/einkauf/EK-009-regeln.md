---
regeldatei_fuer_prozess: EK-009
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-009-ab-anmahnungen-versenden.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-009 - AB-Anmahnungen versenden

## Hinweis
Diese Regeldatei enthaelt das fuer BPMN sichtbare Mindestniveau. Detailfristen und Versandfehlerbehandlung bleiben spaetere Regelfragen.

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-009-001 | start, t1 | Woechentlicher Pruefanlass / Arbeitsroutine | Einkaeuferin startet die AB-Anmahnroutine manuell | Kalender / Arbeitsroutine / Navision | Einkaeuferin AB-Anmahnungen | Routine startet | keine automatische Ausfuehrung bestaetigt | offen | bestaetigt |
| REG-EK-009-002 | t2, gw1 | Routine laeuft | Navision unterstuetzt beim Finden von Bestellungen ohne bestaetigten Liefertermin | offene Bestellungen, Lieferterminstatus, AB-Status | Navision-Routine / Einkauf | anmahnfaellige Bestellungen ja/nein | Selektionskriterien spaeter pruefen | offen | vorlaeufig |
| REG-EK-009-003 | t3 | Anmahnfaellige Bestellung vorhanden | Einkauf initiiert das Senden der AB-Anmahnungen; Navision unterstuetzt beim Versand | Bestellung, Lieferant, Mailadresse | Einkaeuferin AB-Anmahnungen / Navision-Routine | Lieferant erhaelt AB-Mahnung | Mailversandfehler offen | offen | vorlaeufig |
| REG-EK-009-004 | gw2, t4 | Lieferant antwortet nach AB-Anmahnung nicht | Lieferant erhaelt eine weitere AB-Anmahnung | offene Mahnungen, Lieferant, Bestellung | Einkaeuferin AB-Anmahnungen | weitere AB-Anmahnung versendet | Frist bis zur weiteren Anmahnung offen | offen | bestaetigt |
| REG-EK-009-005 | gw3, t5, end_call | Lieferant antwortet auch nach weiterer AB-Anmahnung nicht | Letzte Eskalation ist ein Anruf beim Lieferanten | offene Mahnungen, Lieferant, Bestellung, Telefonnummer | Einkaeuferin AB-Anmahnungen | Lieferant wurde angerufen | Frist bis zum Anruf offen | offen | bestaetigt |

## Regelinterview-Fragen fuer spaeter
- Welche Felder definieren "ohne bestaetigten Liefertermin"?
- Wird jede anmahnfaellige Bestellung angemahnt oder gibt es Ausschlusskriterien?
- Nach welcher Frist wird eine weitere AB-Anmahnung gesendet?
- Nach welcher Frist erfolgt der Anruf?
- Wer kontrolliert Mailversandfehler oder nicht zustellbare AB-Anmahnungen?
