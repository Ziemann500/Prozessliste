# Codex-Befehl: Projekt auf Prozessdefinition, Regelinterview und BPMN transformieren

Fuehre diese Transformation idempotent im aktuellen Repository aus:

1. Lies `AGENTS.md`, `CLAUDE.md`, beide `SKILL.md` Dateien der Skill `prozessinventur`, `prozessinventur/referenz/ziel_und_pruefung.md`, den Einkaufsindex und `inventur_status.json`.
2. Ergaenze, falls noch nicht vorhanden, die Anschlussphase nach der Prozessinventur:
   - Prozessdefinitionsinterviewer nach abgeschlossenem Einkaufs-Inventur-Gate,
   - Regelinterviewer je Prozess,
   - uebergreifende Regeln,
   - Pflicht, je Prozessdefinition eine eigene Markdown-Datei zu fuehren,
   - Pflicht, aus dieser Markdown-Datei BPMN-MD oder BPMN-XML erzeugen zu koennen,
   - Pflicht, aus XML eine gueltige BPMN-Zeichnung importieren zu koennen.
3. Halte `AGENTS.md`, `CLAUDE.md`, `.agents/skills/prozessinventur/SKILL.md` und `.claude/skills/prozessinventur/SKILL.md` inhaltlich konsistent.
4. Lege fehlende Ordner, Referenzen, Templates, Indexdateien und Skripte an:
   - `prozessinventur/referenz/phasenmodell.md`
   - `prozessinventur/referenz/bpmn_konventionen.md`
   - `prozessinventur/templates/prozess_definition_template.md`
   - `prozessinventur/templates/prozessregel_template.md`
   - `prozessinventur/templates/uebergreifende_regel_template.md`
   - `prozessinventur/prozessdefinitionen/`
   - `prozessinventur/regeln/`
   - `prozessinventur/interviews/`
   - `prozessinventur/bpmn/xml/`
   - `prozessinventur/bpmn/zeichnungen/`
   - `scripts/bpmn_from_process_md.py`
   - `scripts/validate_process_definition_phase.py`
5. Erzeuge fuer bestehende Einkaufsprozesse nur vorbereitende Prozessdefinitions- und Regeldateien. Markiere sie als `nicht_begonnen` und `nicht_bereit`, solange der Einkaufsabschluss nicht wirklich erreicht ist.
6. Markiere Einkauf nicht automatisch als abgeschlossen. Pruefe das Gate; wenn der Stand nicht 100 Prozent bzw. nicht abgeschlossen ist, dokumentiere `inventur_gate_to_definition: gesperrt`.
7. Fuehre am Ende aus:
   - `python scripts/validate_process_definition_phase.py --department einkauf`
   - `python scripts/bpmn_from_process_md.py --self-test`
8. Gib eine kurze Zusammenfassung der geaenderten Dateien und der naechsten besten Interviewfrage aus.
