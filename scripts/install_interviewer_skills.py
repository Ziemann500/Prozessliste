#!/usr/bin/env python3
"""Idempotente Installation der Interviewer-Skills.

Dieses Skript wird aus dem Root-Verzeichnis des Codex-Projekts ausgeführt,
nachdem interviewer_skills_prozessinventur_v1.zip dort entpackt wurde.
"""
from __future__ import annotations

from pathlib import Path
import sys

BEGIN = "<!-- BEGIN INTERVIEWER_SKILLS -->"
END = "<!-- END INTERVIEWER_SKILLS -->"
SKILLS = [
    "prozessinventur-interviewer",
    "prozessaufnahme-interviewer",
]
REQUIRED_TEMPLATES = [
    "templates/prozessinventurbericht.md",
    "templates/prozessaufnahmebericht.md",
]
REQUIRED_COMMANDS = [
    "commands/codex/prozessinventur_interview.md",
    "commands/codex/prozessaufnahme_interview.md",
    "commands/codex/install_interviewer_skills.md",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def upsert_marked_section(target: Path, snippet: str) -> bool:
    """Append or replace the marked Interviewer section in target."""
    if not target.exists():
        return False

    original = read_text(target)
    desired_block = snippet.strip()

    begin_count = original.count(BEGIN)
    end_count = original.count(END)

    if begin_count > 1 or end_count > 1:
        raise RuntimeError(f"Doppelte Marker in {target}: {BEGIN} / {END}")

    if BEGIN in original and END in original:
        start = original.index(BEGIN)
        end = original.index(END) + len(END)
        current_block = original[start:end].strip()
        if current_block == desired_block:
            return False
        before = original[:start].rstrip()
        after = original[end:].lstrip()
        new = before + "\n\n" + desired_block + "\n"
        if after:
            new += "\n" + after
    else:
        new = original.rstrip() + "\n\n" + desired_block + "\n"

    if new != original:
        write_text(target, new)
        return True
    return False


def check_file_exists(root: Path, rel: str, warnings: list[str]) -> None:
    if not (root / rel).exists():
        warnings.append(f"Datei fehlt: {rel}")


def main() -> int:
    root = Path.cwd()
    changed: list[str] = []
    warnings: list[str] = []

    agents_snippet = root / "AGENTS_INTERVIEWER_SKILLS_ERGAENZUNG.md"
    claude_snippet = root / "CLAUDE_INTERVIEWER_SKILLS_ERGAENZUNG.md"

    if not agents_snippet.exists():
        warnings.append("AGENTS_INTERVIEWER_SKILLS_ERGAENZUNG.md fehlt.")
    elif (root / "AGENTS.md").exists():
        if upsert_marked_section(root / "AGENTS.md", read_text(agents_snippet)):
            changed.append("AGENTS.md")
    else:
        warnings.append("AGENTS.md fehlt; Abschnitt konnte nicht eingefügt werden.")

    if (root / "CLAUDE.md").exists():
        if claude_snippet.exists():
            if upsert_marked_section(root / "CLAUDE.md", read_text(claude_snippet)):
                changed.append("CLAUDE.md")
        else:
            warnings.append("CLAUDE.md vorhanden, aber CLAUDE_INTERVIEWER_SKILLS_ERGAENZUNG.md fehlt.")

    for skill in SKILLS:
        check_file_exists(root, f".agents/skills/{skill}/SKILL.md", warnings)

    # Claude-Skills nur verlangen, wenn CLAUDE.md oder .claude existiert.
    if (root / "CLAUDE.md").exists() or (root / ".claude").exists():
        for skill in SKILLS:
            check_file_exists(root, f".claude/skills/{skill}/SKILL.md", warnings)

    for rel in REQUIRED_TEMPLATES + REQUIRED_COMMANDS:
        check_file_exists(root, rel, warnings)

    nested = root / ".agents" / "skills" / ".agents" / "skills"
    if nested.exists():
        warnings.append("Verschachtelter Skill-Pfad gefunden: .agents/skills/.agents/skills/")

    print("Installation Interviewer-Skills abgeschlossen.")
    if changed:
        print("Geändert:")
        for item in changed:
            print(f"- {item}")
    else:
        print("Keine Steuerdatei musste geändert werden oder AGENTS.md/CLAUDE.md fehlen.")

    print("Installierte Skills:")
    for skill in SKILLS:
        print(f"- {skill}")

    if warnings:
        print("Hinweise/Warnungen:")
        for warning in warnings:
            print(f"- {warning}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
