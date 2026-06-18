---
regeldatei_fuer_prozess: EK-002
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-002-bedarfe-verteilen.md"
regel_status: vorlaeufig_angelegt
letzte_aktualisierung: 2026-06-14
---

# Prozessregeln EK-002 - Bedarfe verteilen

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Naechste beste Frage: Soll die EK-002 BPMN-Zeichnung fachlich geprueft werden oder mit EK-003 fortfahren?
- Offene Muss-Fragen: fachliche Pruefung der BPMN-Zeichnung

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-002-001 | t3, t4, t5 | Normalverteilung der Bedarfe | Elektronische Teile gehen an den Einkaufsleiter; mechanische Teile gehen an den zweiten Einkaeufer | Warengruppe / Bedarfsposition | Einkaufsleiter | Positionspakete nach Warengruppe | falsche Warengruppe oder falsche Markierung offen | offen | vorlaeufig |
| REG-EK-002-002 | t3, t4, t5 | Restpositionen muessen verteilt werden | Rest wird nach Auslastung gerecht verteilt; Auslastung wird nach Einschaetzung des Einkaufsleiters beurteilt | Einschaetzung des Einkaufsleiters | Einkaufsleiter | Rest-Anteile verteilt | keine separate Hilfsliste dokumentiert | offen | vorlaeufig |
| REG-EK-002-003 | t2, gw1, t6 | Einkaeufer ist krank oder abwesend | Der andere Einkaeufer uebernimmt die gesamte Bearbeitung | Anwesenheit / Verfuegbarkeit | Einkaufsleiter | alle Positionen einem Bearbeiter zugewiesen | Vertreterregel bestaetigt, Detailbeispiel offen | offen | vorlaeufig |
| REG-EK-002-004 | ex1 | Einkaeufer merkt falsch zugeordnete Zeilen und meldet es an den Einkaufsleiter | Bestellvorschlag erneut aufrufen, falsch verteilte Zeilen loeschen und ggf. neu umkopieren | Bestellvorschlag / falsch verteilte Zeilen / Rueckmeldung Einkaeufer | Einkaufsleiter | falsche Verteilung ist bereinigt oder neu zugeordnet | keine systematische technische Erkennung dokumentiert | offen | vorlaeufig |

## Regelinterview-Fragen
- Woran erkennt der Einkaufsleiter die Warengruppe fuer die Verteilung?
- Auslastung wird nach Einschaetzung des Einkaufsleiters beurteilt; keine separate Hilfsliste dokumentiert.
- Gibt es eine Pruefung, ob alle markierten Positionen korrekt kopiert wurden?
- Konkreter Tagesfall wird fuer diese Inventurstufe nicht benoetigt; Ablauf wird seit Jahren praktiziert.
