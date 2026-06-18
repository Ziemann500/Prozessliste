# Installation: BPMN-Optik-Prüfer Skill für Codex

Dieses Paket enthält einen Codex-Skill zur optischen Prüfung und Layoutoptimierung von BPMN-Diagrammen.

## Enthaltene Dateien

```text
.agents/skills/bpmn-optik-pruefer/
├── SKILL.md
├── agents/openai.yaml
├── assets/report_template.md
├── references/layout_rules.md
├── references/scorecard.md
└── scripts/
    ├── bpmn_di_to_svg.py
    └── bpmn_visual_static_check.py
```

## Installation im Codex-Projekt

1. ZIP in das Root-Verzeichnis deines Codex-/Git-Projekts entpacken.
2. Danach sollte folgende Datei existieren:

```text
<repo-root>/.agents/skills/bpmn-optik-pruefer/SKILL.md
```

3. Codex im Projektverzeichnis starten oder neu starten.
4. Den Skill explizit verwenden:

```text
$bpmn-optik-pruefer Prüfe processes/bestellung.bpmn optisch, erzeuge eine SVG-Vorschau und verbessere nur die Layoutinformationen, bis mindestens 9,5/10 erreicht sind.
```

Codex kann Skills auch implizit auswählen, wenn die Aufgabe zur Beschreibung des Skills passt. Für kritische Prüfläufe ist die explizite Nennung mit `$bpmn-optik-pruefer` empfehlenswert.

## Optionale Projektregel in AGENTS.md

Du kannst zusätzlich den Inhalt aus `AGENTS_SNIPPET.md` in deine Projektdatei `AGENTS.md` übernehmen. Dadurch wird Codex angewiesen, den Optik-Prüfer bei BPMN-Layoutaufgaben immer zu nutzen.

## Prüfbefehle

Statische DI-Prüfung:

```bash
python .agents/skills/bpmn-optik-pruefer/scripts/bpmn_visual_static_check.py processes/bestellung.bpmn \
  --output reports/bestellung.visual.json \
  --markdown reports/bestellung.visual.md \
  --min-score 9.5
```

SVG-Vorschau aus BPMN-DI erzeugen:

```bash
python .agents/skills/bpmn-optik-pruefer/scripts/bpmn_di_to_svg.py processes/bestellung.bpmn \
  --output reports/bestellung.preview.svg
```

## Bedeutung des Qualitäts-Gates

Der Skill gibt ein Diagramm nur frei, wenn:

- Score >= 9,5/10 erreicht ist,
- keine harten Sperrkriterien aktiv sind,
- die fachliche Prozesslogik nicht für Layoutzwecke verändert wurde.

Bei Score < 9,5 muss Codex verbessern oder transparent „nicht bestanden“ melden.

## Quellen zur Codex-Skill-Struktur

- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/concepts/customization
