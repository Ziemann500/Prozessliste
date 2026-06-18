#!/usr/bin/env python3
"""Prüft die Installation der Interviewer-Skills."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path.cwd()
BEGIN = "<!-- BEGIN INTERVIEWER_SKILLS -->"
END = "<!-- END INTERVIEWER_SKILLS -->"
SKILLS = [
    "prozessinventur-interviewer",
    "prozessaufnahme-interviewer",
]
REQUIRED = [
    "AGENTS_INTERVIEWER_SKILLS_ERGAENZUNG.md",
    "EIN_PROMPT_FUER_CODEX_DESKTOP.md",
    "templates/prozessinventurbericht.md",
    "templates/prozessaufnahmebericht.md",
    "commands/codex/install_interviewer_skills.md",
    "commands/codex/prozessinventur_interview.md",
    "commands/codex/prozessaufnahme_interview.md",
]


def fail(msg: str, errors: list[str]) -> None:
    errors.append(msg)


def check_marker(path: Path, label: str, errors: list[str]) -> None:
    if not path.exists():
        fail(f"{label} fehlt: {path}", errors)
        return
    text = path.read_text(encoding="utf-8")
    if text.count(BEGIN) != 1:
        fail(f"{label}: Marker {BEGIN} muss genau einmal vorkommen.", errors)
    if text.count(END) != 1:
        fail(f"{label}: Marker {END} muss genau einmal vorkommen.", errors)
    for skill in SKILLS:
        if skill not in text:
            fail(f"{label}: Skillname fehlt im Abschnitt: {skill}", errors)


def main() -> int:
    errors: list[str] = []

    for skill in SKILLS:
        p = ROOT / ".agents" / "skills" / skill / "SKILL.md"
        if not p.exists():
            fail(f"Skill fehlt: {p.relative_to(ROOT)}", errors)
        else:
            txt = p.read_text(encoding="utf-8")
            if f"name: {skill}" not in txt:
                fail(f"Skill {skill}: YAML-name fehlt oder ist falsch.", errors)

    if (ROOT / ".claude").exists() or (ROOT / "CLAUDE.md").exists():
        for skill in SKILLS:
            p = ROOT / ".claude" / "skills" / skill / "SKILL.md"
            if not p.exists():
                fail(f"Claude-Skill fehlt: {p.relative_to(ROOT)}", errors)

    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            fail(f"Pflichtdatei fehlt: {rel}", errors)

    check_marker(ROOT / "AGENTS_INTERVIEWER_SKILLS_ERGAENZUNG.md", "AGENTS-Ergänzungsdatei", errors)
    if (ROOT / "AGENTS.md").exists():
        check_marker(ROOT / "AGENTS.md", "AGENTS.md", errors)

    if (ROOT / "CLAUDE.md").exists():
        check_marker(ROOT / "CLAUDE.md", "CLAUDE.md", errors)

    nested = ROOT / ".agents" / "skills" / ".agents" / "skills"
    if nested.exists():
        fail("Falscher verschachtelter Skill-Pfad gefunden: .agents/skills/.agents/skills/", errors)

    if errors:
        print("Interviewer-Skill-Prüfung: FEHLER")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Interviewer-Skill-Prüfung: OK")
    for skill in SKILLS:
        print(f"- {skill}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
