# Ein Prompt für Codex Desktop: Interviewer-Skills installieren

Arbeite im Root-Verzeichnis dieses Codex-Projekts.

Installiere die zwei Interviewer-Skills für Prozessinventur und Prozessaufnahme vollständig und idempotent.

## Ziel

Das Projekt soll künftig verbindlich zwischen Prozessinventur und Prozessaufnahme unterscheiden:

- `prozessinventur-interviewer`: Welche Prozesse gibt es überhaupt?
- `prozessaufnahme-interviewer`: Wie läuft ein einzelner Prozess vollständig und BPMN-fähig ab?

Die Skills müssen vor `md-bpmn-faehigkeitspruefer` in die Projektlogik eingebaut werden.

## Vorgehen

1. Analysiere kurz die vorhandene Projektstruktur.
2. Prüfe, ob die Skills bereits durch das entpackte Paket unter `.agents/skills/` vorhanden sind.
3. Falls `.claude/skills/` existiert oder durch das Paket vorhanden ist, prüfe auch die Claude-Skill-Dateien.
4. Führe nach Möglichkeit das Installationsskript aus:

```bash
python scripts/install_interviewer_skills.py
```

5. Falls das Skript nicht ausführbar ist, führe dieselben Schritte manuell aus:
   - AGENTS.md mit dem Abschnitt aus `AGENTS_INTERVIEWER_SKILLS_ERGAENZUNG.md` erweitern
   - CLAUDE.md analog erweitern, falls vorhanden
   - keine doppelten Marker erzeugen
   - vorhandene Inhalte nicht löschen

6. Prüfe anschließend:

```bash
python scripts/check_interviewer_skills.py
```

7. Falls vorhanden, führe zusätzlich die bestehende Projektprüfung aus:

```bash
python scripts/check_project.py
npm test
```

Wenn ein Befehl nicht existiert, nicht abbrechen, sondern im Abschlussbericht erwähnen.

## Verbindliche Anforderungen

- Die Skills müssen liegen unter:
  - `.agents/skills/prozessinventur-interviewer/SKILL.md`
  - `.agents/skills/prozessaufnahme-interviewer/SKILL.md`
- Falls `.claude/skills/` im Projekt genutzt wird, müssen sie zusätzlich liegen unter:
  - `.claude/skills/prozessinventur-interviewer/SKILL.md`
  - `.claude/skills/prozessaufnahme-interviewer/SKILL.md`
- AGENTS.md muss den Abschnitt `INTERVIEWER_SKILLS` enthalten.
- CLAUDE.md muss den Abschnitt ebenfalls enthalten, falls CLAUDE.md existiert.
- Die Templates müssen vorhanden sein:
  - `templates/prozessinventurbericht.md`
  - `templates/prozessaufnahmebericht.md`
- Die Codex-Befehle müssen vorhanden sein:
  - `commands/codex/prozessinventur_interview.md`
  - `commands/codex/prozessaufnahme_interview.md`
- Keine bestehenden Prozessinhalte löschen.
- Keine bestehenden Skills ersetzen.
- Keine fachlichen Informationen erfinden.
- Keine falschen Pfade wie `.agents/skills/.agents/skills/` erzeugen.

## Gewünschte Skill-Reihenfolge nach Installation

1. `prozessinventur-interviewer`
2. `prozessaufnahme-interviewer`
3. `md-bpmn-faehigkeitspruefer`
4. `regel-gateway-pruefer`
5. `e2e-schnittstellen-pruefer`
6. `erp-fit-gap-pruefer`
7. `artefakt-konsistenz-pruefer`
8. fachliche XML-Erzeugung
9. Optik-XML- / BPMN-Erzeugung
10. `bpmn-optik-pruefer`
11. `bpmn-rueckfuehrungs-pruefer`
12. Korrektur an Ursprungsebene
13. Neuerzeugung nachgelagerter Artefakte
14. Abschlussbewertung

Wenn einzelne nachgelagerte Skills noch nicht vorhanden sind, nur die Reihenfolge dokumentieren und nichts erfinden.

## Abschlussbericht

Berichte am Ende kurz:

- angelegte oder vorhandene Skill-Dateien
- geänderte Steuerdateien
- angelegte Templates
- angelegte Codex-Befehle
- Ergebnis von `check_interviewer_skills.py`
- Ergebnis vorhandener Projektprüfungen
- offene Hinweise

Stoppe erst, wenn die beiden Interviewer-Skills sauber in das Projekt eingebaut und geprüft sind.
