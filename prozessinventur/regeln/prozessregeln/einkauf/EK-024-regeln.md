---
regeldatei_fuer_prozess: EK-024
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-024-bestellposition-stornieren.md"
regel_status: abgrenzung_dokumentiert
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-024 - Bestellposition stornieren

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Regelinterview angelegt.
Die Abgrenzung zur EK-012-Reservierungspostenlogik ist dokumentiert:
EK-024 storniert eine Bestellposition in Navision, nicht einen Reservierungsposten.
Regeldetails zu Stornobedingungen und Stornokosten muessen spaeter bestaetigt werden.

## Interviewstand
- Status: Abgrenzung dokumentiert, Detailregeln offen
- Naechste beste Frage: Welche fachlichen Kriterien entscheiden, ob eine Bestellposition storniert, weiter geklaert oder durch eine Neubestellung ersetzt wird?
- Geklaert: Storno eines Reservierungspostens bei FA-/VA-Verschiebung gehoert nicht zu EK-024, sondern zu EK-012/MW-002/MW-004.
- Offene Muss-Fragen: genaue Stornobedingungen, Stornokosten, Lieferantenreaktion, Eskalation bei nicht akzeptiertem Storno, eindeutiger BPMN-Bezug

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-024-001 | t1 Stornobedarf pruefen | Stornobedarf fuer bestehende Bestellposition entsteht | Einkauf prueft, warum die Bestellposition nicht wie bestellt weiterlaufen soll | Bestellung, Bestellposition, Stornogrund, Bedarfslage, ggf. Lieferantenmeldung | Einkaeufer | Entscheidungsvorbereitung fuer Storno oder Klaerung | Stornogrund unklar; Bedarfslage nicht eindeutig | offen | in Arbeit |
| REG-EK-024-002 | gw1 Storno entscheiden | Stornobedarf ist geprueft | Einkaeufer entscheidet, ob die Bestellposition storniert wird | Bedarfslage, Lieferlage, AB-Abweichung, Lieferantenproblem, ggf. Folgebedarf | Einkaeufer | Entscheidung Storno ja/nein | Storno fachlich oder wirtschaftlich unklar; Stornokosten offen | offen | offen |
| REG-EK-024-003 | t3 Bestellposition in Navision stornieren | Storno entschieden | Storno-Objekt ist die Bestellposition in Navision | Bestellung / Bestellposition in Navision | Einkaeufer | Bestellposition ist storniert | Reservierungsposten ist betroffen: kein EK-024-Pfad, sondern EK-012/MW | offen | abgrenzung dokumentiert |
| REG-EK-024-004 | t4 Lieferant informieren | Bestellposition wurde storniert oder soll storniert werden | Lieferant wird ueber das Storno informiert | Bestellung, Bestellposition, Stornomitteilung | Einkaeufer | Lieferant ist informiert | Lieferant akzeptiert Storno nicht oder meldet Kosten | offen | offen |
| REG-EK-024-005 | gw2 Ersatzbedarf oder Klaerungsbedarf? | Bestellposition wird storniert oder Storno ist strittig | Einkauf entscheidet, ob EK-006 Neubestellung oder weitere Lieferantenklaerung angestossen wird | Bedarfslage, Lieferantenreaktion, Ersatzbedarf, Fehlteillage | Einkaeufer | Folgeprozess EK-006 oder Klaerung gestartet; sonst Prozessende | Ersatzbedarf beruehrt Fehlteil oder Reservierung: Rueckwirkung auf EK-012/MW pruefen | offen | in Arbeit |
