# BPMN-Rueckfuehrungs-Pruefer Installation

Stand: 2026-06-16

## Ergebnis

Der Skill `bpmn-rueckfuehrungs-pruefer` wurde fuer Codex und Claude
installiert und in die Projektregeln eingebunden.

## Zweck

Der Skill bestimmt bei Befunden aus Review, Optik, XML, Zeichnung,
Beschreibungs-PDF, ERP-/E2E-Pruefung oder externer Bewertung die richtige
Ursprungsebene fuer die Korrektur.

## Grundregel

Fachliche Befunde duerfen nicht direkt in XML, Layout, Zeichnung, Beschreibung
oder ZIP korrigiert werden, bevor die richtige Ursprungsebene bestimmt wurde.

## Angelegte Dateien

- `.agents/skills/bpmn-rueckfuehrungs-pruefer/SKILL.md`
- `.claude/skills/bpmn-rueckfuehrungs-pruefer/SKILL.md`
- `commands/codex/bpmn_rueckfuehrungs_pruefung.md`
- `templates/bpmn_rueckfuehrungsbericht.md`

## Geaenderte Dateien

- `AGENTS.md`
- `CLAUDE.md`
- `.agents/skills/artefakt-konsistenz-pruefer/SKILL.md`
- `.claude/skills/artefakt-konsistenz-pruefer/SKILL.md`
