# Interviewer-Skills für Prozessinventur und Prozessaufnahme

Dieses Paket ergänzt ein Codex-Projekt um zwei Skills:

- `prozessinventur-interviewer`
- `prozessaufnahme-interviewer`

Die Skills trennen Prozessinventur und Prozessaufnahme sauber voneinander.

## Installation

1. ZIP im Root-Ordner des Codex-Projekts entpacken.
2. Codex Desktop im Projekt öffnen.
3. Den Inhalt von `EIN_PROMPT_FUER_CODEX_DESKTOP.md` als einzigen Prompt ausführen.

Alternativ manuell:

```bash
python scripts/install_interviewer_skills.py
python scripts/check_interviewer_skills.py
```

## Enthaltene Dateien

- `.agents/skills/prozessinventur-interviewer/SKILL.md`
- `.agents/skills/prozessaufnahme-interviewer/SKILL.md`
- `.claude/skills/prozessinventur-interviewer/SKILL.md`
- `.claude/skills/prozessaufnahme-interviewer/SKILL.md`
- `AGENTS_INTERVIEWER_SKILLS_ERGAENZUNG.md`
- `CLAUDE_INTERVIEWER_SKILLS_ERGAENZUNG.md`
- `templates/prozessinventurbericht.md`
- `templates/prozessaufnahmebericht.md`
- `commands/codex/install_interviewer_skills.md`
- `commands/codex/prozessinventur_interview.md`
- `commands/codex/prozessaufnahme_interview.md`
- `scripts/install_interviewer_skills.py`
- `scripts/check_interviewer_skills.py`
- `EIN_PROMPT_FUER_CODEX_DESKTOP.md`

## Wichtig

Das Paket löscht keine vorhandenen Prozessinhalte. Fehlende Informationen werden als offene Fragen dokumentiert und nicht erfunden.
