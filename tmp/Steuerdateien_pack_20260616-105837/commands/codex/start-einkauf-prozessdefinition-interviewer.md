# Codex-Befehl: Einkaufs-Prozessdefinition per Interview starten

Nur ausfuehren, wenn das Einkaufs-Inventur-Gate freigegeben ist.

Arbeite als Prozessdefinitions-Interviewer fuer Einkauf:
1. Lies `AGENTS.md`, `prozessinventur/referenz/phasenmodell.md`, `prozessinventur/referenz/bpmn_konventionen.md`, `prozessinventur/state/phase_status.json` und `prozessinventur/prozessdefinitionen/einkauf/_index.md`.
2. Wenn `inventur_gate_to_definition` nicht freigegeben ist, stoppe fachlich und nenne die blockierenden Luecken.
3. Wenn freigegeben, beginne mit genau einem Prozess. Standard: EK-001, falls kein anderer Prozess genannt wurde.
4. Oeffne Inventurdatei, Prozessdefinitionsdatei und Prozessregeldatei.
5. Stelle nur eine Hauptfrage: Was ist der eindeutige fachliche Startpunkt und was ist der eindeutige fachliche Endzustand dieses Prozesses?
6. Speichere nach jeder Antwort Prozessdefinition, Regeldatei, Index und `phase_status.json`.
7. Setze `bpmn_status` erst auf `md_notation_bereit`, wenn `python scripts/bpmn_from_process_md.py --validate-only <datei>` fehlerfrei ist.
