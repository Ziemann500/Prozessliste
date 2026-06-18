---
regeldatei_fuer_prozess: EK-001
abteilung: Einkauf / Materialwirtschaft
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md"
regel_status: vorlaeufig_angelegt
letzte_aktualisierung: 2026-06-14
---

# Prozessregeln EK-001 - Bestellvorschlag aus Planungslauf-Output erzeugen

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Naechste beste Frage: Wie wird erkannt und korrigiert, wenn ein Bedarf faelschlich in einem anderen Bestellvorschlag liegt oder dort geloescht wurde?
- Offene Muss-Fragen: Fehlerfall mehrfacher Bestellvorschlaege, konkretes Beispiel, fachliche Validierung

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-001-001 | gw1, t3, t4 | Bestellvorschlag wird geoeffnet oder erzeugt | Ein Bedarf wird nur angezeigt, wenn seine Nummer noch in keinem anderen Bestellvorschlag enthalten ist | Bedarfsergebnis aus MW-001, Bedarfsnummer / Positionsnummer, vorhandene Bestellvorschlaege | Einkauf / Materialwirtschaft | Bedarf wird entweder angezeigt oder nicht erneut angezeigt | Fehlerfall bei falscher Zuordnung oder Loeschung ist offen | offen | vorlaeufig |
| REG-EK-001-002 | t5 | Bedarf wird im aktuellen Bestellvorschlag angezeigt | Bedarfsspalten 0M bis 6M und Allzeitbedarf werden aus dem Planungslauf-Output bereitgestellt | Bedarfsergebnis aus MW-001 | Einkauf / Materialwirtschaft | zeitliche Bedarfssicht im Bestellvorschlag | falsche Berechnung gehoert zu MW-001 / Regeldatenbank | offen | vorlaeufig |

## Regelinterview-Fragen
- Wie eindeutig ist die Bedarfsnummer / Positionsnummer?
- Was passiert, wenn ein Bedarf in einem anderen Bestellvorschlag liegt, dort aber nicht weiterbearbeitet wird?
- Was passiert, wenn ein anderer Bestellvorschlag geloescht wird?
- Gibt es eine Kontrollliste fuer nicht mehr sichtbare oder haengende Bedarfe?
- Gibt es einen konkreten Fall, an dem der Nummernabgleich validiert werden kann?
