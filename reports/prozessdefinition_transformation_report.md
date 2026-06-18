# Transformationsbericht Prozessdefinition / Regeln / BPMN

Datum: 2026-06-10

## Entscheidung
Thomas hat die Transformation am 2026-06-10 ausdruecklich freigegeben.
Die Freigabe gilt als Teiltransformation, weil EK-020 Lieferantenbewertung
noch offen bleibt und spaeter fachlich zu Ende gefuehrt wird.

## Uebernommene Artefakte
- Bestehende Prozessinventur Einkauf und Lager bleibt erhalten.
- Bestehende Einkaufsprozessdateien bleiben fuehrende Inventurquelle.
- `Zusammenfassung_prozessdefinition_bpmn.zip` wurde als Strukturvorlage
  fuer die Anschlussphase verwendet.

## Erweiterte Artefakte
- `AGENTS.md`: Teiltransformation dokumentiert.
- `CLAUDE.md`: Teiltransformation dokumentiert.
- `prozessinventur/referenz/phasenmodell.md`: Teilfreigabe und Grenzen
  ergaenzt.
- `prozessinventur/state/phase_status.json`: Einkauf auf
  `teilfreigegeben` gesetzt.
- `prozessinventur/prozessdefinitionen/einkauf/_index.md`: aktueller
  Einkaufsstand vom 2026-06-10 nachgezogen.

## Neu erzeugte Artefakte
- `prozessinventur/prozessdefinitionen/`
- `prozessinventur/regeln/`
- `prozessinventur/interviews/`
- `prozessinventur/bpmn/`
- `prozessinventur/referenz/bpmn_konventionen.md`
- `prozessinventur/templates/prozess_definition_template.md`
- `prozessinventur/templates/prozessregel_template.md`
- `prozessinventur/templates/uebergreifende_regel_template.md`
- `prozessinventur/templates/prozessdefinitions_interview_template.md`
- `prozessinventur/templates/regelinterview_template.md`
- `commands/`
- `scripts/bpmn_from_process_md.py`
- `scripts/validate_process_definition_phase.py`

## Offene Interviews
- EK-020 Lieferantenbewertung durchfuehren bleibt offen.
- Alle Prozessdefinitionsdateien sind Interview-Startpunkte und noch nicht
  fachlich definiert.
- Alle Regeldateien sind vorbereitet, aber noch nicht interviewgestuetzt
  validiert.

## BPMN-Readiness
- BPMN-Struktur ist vorbereitet.
- BPMN-MD und BPMN-XML sind noch nicht fachlich belastbar.
- Kein Einkaufsprozess ist final BPMN-validiert.
- Lager ist nicht transformiert.

## Offene Risiken
- Einkauf darf nicht als abgeschlossen oder 100 % gemeldet werden.
- EK-020 kann spaeter noch Regeln, Ausnahmen oder Schnittstellen liefern, die
  in Prozessdefinitionen oder uebergreifende Regeln nachgezogen werden muessen.
- Die Lagerinventur steht noch aus und kann weitere E2E-Schnittstellen
  sichtbar machen.

## Naechster empfohlener Schritt
Mit EK-001 Bestellvorschlag generieren in die Prozessdefinitionsphase starten
oder vorher EK-020 Lieferantenbewertung fachlich abschliessen.
