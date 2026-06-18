#!/usr/bin/env python3
"""Idempotente Installation der Zusatz-Skills fuer Prozessinventur/ERP.

Dieses Skript wird aus dem Root-Verzeichnis des Projekts ausgefuehrt, nachdem
zusatz_skills_prozessinventur_erp_v1.zip dort entpackt wurde.
"""
from __future__ import annotations

from pathlib import Path
import sys

BEGIN = "<!-- BEGIN ZUSATZ_SKILLS_PROZESSINVENTUR_ERP -->"
END = "<!-- END ZUSATZ_SKILLS_PROZESSINVENTUR_ERP -->"
SKILLS = [
    "regel-gateway-pruefer",
    "e2e-schnittstellen-pruefer",
    "erp-fit-gap-pruefer",
    "artefakt-konsistenz-pruefer",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def upsert_marked_section(target: Path, snippet: str) -> bool:
    """Append or replace the marked Zusatz-Skills section in target.

    Returns True if the file was changed. The operation is intentionally
    idempotent: a second run must not keep rewriting AGENTS.md/CLAUDE.md.
    """
    if not target.exists():
        return False
    original = read_text(target)
    desired_block = snippet.strip()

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


def main() -> int:
    root = Path.cwd()
    changed = []
    warnings = []

    agents_snippet = root / "AGENTS_ZUSATZ_SKILLS_ERGAENZUNG.md"
    claude_snippet = root / "CLAUDE_ZUSATZ_SKILLS_ERGAENZUNG.md"

    if not agents_snippet.exists():
        warnings.append("AGENTS_ZUSATZ_SKILLS_ERGAENZUNG.md fehlt.")
    else:
        if upsert_marked_section(root / "AGENTS.md", read_text(agents_snippet)):
            changed.append("AGENTS.md")

    if (root / "CLAUDE.md").exists():
        if claude_snippet.exists():
            if upsert_marked_section(root / "CLAUDE.md", read_text(claude_snippet)):
                changed.append("CLAUDE.md")
        else:
            warnings.append("CLAUDE.md vorhanden, aber CLAUDE_ZUSATZ_SKILLS_ERGAENZUNG.md fehlt.")

    for base in [root / ".agents" / "skills", root / ".claude" / "skills"]:
        if base.parts[-2] == ".claude" and not (root / ".claude").exists():
            continue
        for skill in SKILLS:
            skill_file = base / skill / "SKILL.md"
            if not skill_file.exists():
                warnings.append(f"Skill fehlt: {skill_file.relative_to(root)}")

    nested = root / ".agents" / "skills" / ".agents" / "skills"
    if nested.exists():
        warnings.append("Verschachtelter Skill-Pfad gefunden: .agents/skills/.agents/skills/")

    print("Installation Zusatz-Skills Prozessinventur/ERP abgeschlossen.")
    if changed:
        print("Geaendert:")
        for item in changed:
            print(f"- {item}")
    else:
        print("Keine Steuerdatei musste geaendert werden oder AGENTS.md/CLAUDE.md fehlen.")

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
