---
regeldatei_fuer_prozess: EK-023
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-023-teillieferung-vorab-abrufen.md"
regel_status: abgrenzung_dokumentiert
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-023 - Teillieferung vorab abrufen

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Regelinterview angelegt.
Die Abgrenzung zu EK-021, EK-006 und EK-012 ist dokumentiert:
Zuerst wird die vollstaendige Terminvorziehung geprueft; wenn nur eine Teilmenge frueher lieferbar ist, wird gesplittet; eine kleine separate Vorabmenge fuehrt zu EK-006.
Regeldetails zu Kosten, Freigabe und AB-Nachverfolgung muessen spaeter bestaetigt werden.

## Interviewstand
- Status: Abgrenzung dokumentiert, Detailregeln offen
- Naechste beste Frage: Nach welchen Kriterien wird `sinnvoll` bei separater Vorabbestellung bewertet?
- Geklaert: Vollstaendige Terminvorziehung gehoert zu EK-021; separate Vorabbestellung wird ueber EK-006 ausgeloest; wenn keine Vorziehung oder Teilmenge moeglich ist, geht die Rueckmeldung an EK-012.
- Geklaert: Eine separate Vorabbestellung statt Split wird gewaehlt, wenn sie moeglich und fachlich sinnvoll ist.
- Offene Muss-Fragen: Kosten-/Freigabelogik, Entscheidungskriterium Split versus separate Vorabbestellung, AB-Nachverfolgung, BPMN-Bezug

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-023-001 | t1 Fehlteilbedarf und benoetigte Teilmenge pruefen | Fehlteilbedarf oder Fehlteile-Meeting meldet dringende Teilmenge | Einkauf prueft benoetigte Menge, bestehende Bestellung und Dringlichkeit | Fehlteileliste, Bestellung, benoetigte Teilmenge, Bedarfstermin | Einkaeufer | Entscheidungsvorbereitung | Teilmenge oder Bedarfstermin unklar | offen | in Arbeit |
| REG-EK-023-002 | gw1 Gesamtmenge vorziehbar? | Bestehende Bestellung hat zu spaeten Termin | Zuerst wird geprueft, ob die Gesamtmenge vorgezogen werden kann; wenn ja, gehoert der Pfad zu EK-021 | Bestellung, Liefertermin, Lieferantenrueckmeldung | Einkaeufer | Gesamtvorziehung oder Uebergang zur Teilmengenpruefung | Lieferant gibt keine belastbare Aussage | offen | abgrenzung dokumentiert |
| REG-EK-023-003 | gw2 Teilmenge frueher lieferbar? | Gesamtmenge kann nicht oder nicht ausreichend vorgezogen werden | Lieferant wird gefragt, ob wenigstens eine Teilmenge frueher lieferbar ist | benoetigte Teilmenge, Lieferantenrueckmeldung, Liefertermin | Einkaeufer | Teilmenge / Termin entschieden | Teilmenge reicht fachlich nicht aus | offen | in Arbeit |
| REG-EK-023-004 | t4 Bestellung splitten oder Teiltermin pflegen | Teilmenge ist frueher lieferbar | Bestellung wird gesplittet bzw. Bestellzeile/Teiltermin wird gepflegt | Navision Bestellung, Teilmenge, Restmenge, Liefertermin | Einkaeufer | gesplittete Bestellung oder Teiltermin | Kosten, Fracht oder AB-Aenderung unklar | offen | offen |
| REG-EK-023-005 | gw3 Kleine Vorabmenge separat bestellen? | Kleine dringende Fehlmenge soll separat gedeckt werden | Einkauf stoesst eine separate Vorabbestellung ueber EK-006 an, wenn dies moeglich und fachlich sinnvoll ist | Fehlmenge, Lieferant, Preis/Termin, Dringlichkeit, Machbarkeit | Einkaeufer | EK-006 als Folgeprozess | Freigabe, Kostenfrage oder Sinnhaftigkeit unklar | offen | bestaetigt auf Mindestniveau |
| REG-EK-023-006 | t6 Rueckmeldung an Fehlteilemanagement geben | Weder Gesamtmenge noch Teilmenge kann vorgezogen werden | Rueckmeldung geht an EK-012, damit Fehlteilemanagement Massnahme neu bewertet | Lieferantenrueckmeldung, Fehlteillage | Einkaeufer | EK-012 aktualisiert | keine alternative Massnahme bekannt | offen | abgrenzung dokumentiert |
