---
regeldatei_fuer_prozess: EK-021
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-021-liefertermin-vorziehen.md"
regel_status: abgrenzung_dokumentiert
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-021 - Liefertermin vorziehen

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Regelinterview angelegt.
Die Abgrenzung zu EK-023 und EK-012 ist dokumentiert:
EK-021 betrifft die vollstaendige Vorziehung der Gesamtmenge; wenn nur eine Teilmenge frueher moeglich ist, geht der Pfad zu EK-023; wenn keine Vorziehung moeglich ist, geht die Rueckmeldung an EK-012.
Die Dokumentation der Lieferantenzusage erfolgt durch Eintrag des neuen Termins in der Bestellung.
Wenn der Lieferant den neuen Termin muendlich zusagt, wird keine AB aktiv angefordert.
Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin; EK-012 muss Massnahmen ergreifen.
Termine vorziehen wird von der Einkaeuferin durchgefuehrt.

## Interviewstand
- Status: Abgrenzung dokumentiert, Detailregeln offen
- Naechste beste Frage: Nach welchen Detailkriterien gilt Materialbeschaffung im Fehlteilemanagement als nicht moeglich?
- Geklaert: Vollstaendige Terminvorziehung gehoert zu EK-021; Teillieferung/Split gehoert zu EK-023; Nicht-Machbarkeit geht an EK-012.
- Geklaert: Der zugesagte neue Termin wird in die Bestellung eingetragen.
- Geklaert: Bei muendlicher Zusage wird keine AB aktiv angefordert.
- Geklaert: Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen.
- Geklaert: Massnahmenprioritaet in EK-012 ist Materialbeschaffung vor Terminverschiebung; bei Fertigung zuerst Produktion und danach Vertrieb/Projektierung, bei Handelsware direkt Verkaufsauftrag.
- Geklaert: Termine vorziehen wird von der Einkaeuferin durchgefuehrt.
- Offene Muss-Fragen: Detailkriterien fuer nicht moegliche Materialbeschaffung, Fallback-Endzustand, BPMN-Bezug

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-021-001 | t1 Bedarf fuer Vorziehung pruefen | Fehlteilbedarf oder kritischer Bedarf hat zu spaeten bestaetigten Liefertermin | Einkaeuferin prueft, ob eine Vorziehung der bestehenden Bestellung sinnvoll angefragt wird | Fehlteillage, Bestellung, Liefertermin, Bedarfstermin | Einkaeuferin | Entscheidungsvorbereitung | Bedarfstermin oder Fehlteillage unklar | offen | in Arbeit |
| REG-EK-021-002 | t2 Lieferant wegen frueherem Termin kontaktieren | Vorziehung soll versucht werden | Lieferant wird per Telefon oder Mail nach frueherem Termin gefragt | Bestellung, Artikel, Menge, Liefertermin, Bedarfstermin | Einkaeuferin | Anfrage an Lieferant | Lieferant antwortet nicht oder Aussage ist unverbindlich | offen | in Arbeit |
| REG-EK-021-003 | gw1 Gesamtmenge frueher lieferbar? | Lieferant hat rueckgemeldet | Wenn Gesamtmenge frueher lieferbar ist, bleibt der Pfad in EK-021; wenn nur Teilmenge frueher moeglich ist, geht der Pfad zu EK-023; wenn nichts moeglich ist, geht die Rueckmeldung an EK-012 | Lieferantenrueckmeldung, Menge, Termin | Einkaeuferin | Folgeweg festgelegt | Rueckmeldung nicht belastbar | offen | abgrenzung dokumentiert |
| REG-EK-021-004 | t4 Neuen Termin in Bestellung eintragen | Lieferant sagt frueheren Termin fuer Gesamtmenge zu | Neuer Termin wird in die Bestellung eingetragen und dokumentiert dadurch die Terminvorziehung | Navision Bestellung, neuer Liefertermin | Einkaeuferin | neuer Termin in Bestellung eingetragen | AB-Nachverfolgung bleibt zu klaeren | offen | bestaetigt |
| REG-EK-021-005 | t5 AB-Bedarf pruefen | Termin wurde vorgezogen oder Lieferant bestaetigt Aenderung | Bei muendlicher Zusage wird keine AB aktiv angefordert; andere AB-Faelle werden ueber EK-008 nachgehalten | geaenderte Bestellung, Lieferantenrueckmeldung, Zusageform, AB | Einkaeuferin | keine AB-Anforderung bei muendlicher Zusage oder EK-008-Nachverfolgung | unklarer Zusageweg | offen | bestaetigt |
| REG-EK-021-006 | t6 Rueckmeldung an EK-012 oder EK-023 geben | Gesamtvorziehung ist nicht moeglich oder nur Teilmenge moeglich | Bei Teilmenge wird EK-023 fortgesetzt; bei Nicht-Machbarkeit gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen | Lieferantenrueckmeldung, Fehlteillage | Einkaeuferin | EK-023 gestartet oder EK-012-Massnahmenbedarf ausgeloest | konkrete Massnahme wird im Fehlteilemanagement entschieden | offen | bestaetigt |
