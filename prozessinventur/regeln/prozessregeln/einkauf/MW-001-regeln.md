---
regeldatei_fuer_prozess: MW-001
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/MW-001-planungslauf-durchfuehren.md"
regel_status: vorlaeufig_angelegt
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln MW-001 - Planungslauf durchfuehren

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Naechste beste Frage: Welche Detailregeln nutzt der Planungslauf fuer die stueckgenaue Berechnung?
- Offene Muss-Fragen: Berechnungslogik, genaue Nutzung der Preisdatenbank

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-MW-001-001 | t3 | Nachtlicher Planungslauf wertet Daten aus | Bedarf wird stueckgenau berechnet; Detailformel spaeter in Regeldatenbank definieren | Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, Bestellungen, Lagerbestand, Wiederbeschaffungszeiten, Preisdatenbank | System / Materialwirtschaft | berechnetes Bedarfsergebnis | falsche oder fehlende Daten koennen falschen Bedarf erzeugen | offen | offen |
| REG-MW-001-002 | t4 | Bedarfsergebnis wurde berechnet | Ergebnis wird in 0M bis 6M und Allzeitbedarf bereitgestellt | berechnetes Bedarfsergebnis | System / Materialwirtschaft | Bedarfsspalten fuer EK-001 | Lauf nicht erfolgreich -> ERP-Verantwortlicher prueft Ursache; in der Regel naechster Nachtlauf | offen | vorlaeufig |

## Regelinterview-Fragen
- Welche Datenfelder gehen konkret in die stueckgenaue Berechnung ein?
- Welche Rolle spielen Wiederbeschaffungszeiten bei der zeitlichen Einordnung?
- Welche Informationen aus der Preisdatenbank werden konkret genutzt?
- Was passiert bei fehlenden oder unplausiblen Stammdaten?
- Welche seltenen technischen Stoerungen loesen mehr aus als Ursachenpruefung und Warten auf den naechsten Nachtlauf?
