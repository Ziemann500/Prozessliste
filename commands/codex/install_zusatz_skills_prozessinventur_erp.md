Installiere das Zusatz-Skillpaket für Prozess-, BPMN- und ERP-Reifegrad 9+.

Arbeite im Root-Verzeichnis dieses Codex-Projekts.

Ziel:
- Vier zusätzliche Skills müssen installiert werden:
  - regel-gateway-pruefer
  - e2e-schnittstellen-pruefer
  - erp-fit-gap-pruefer
  - artefakt-konsistenz-pruefer
- Die Skills müssen unter .agents/skills/<skill-name>/SKILL.md liegen.
- Falls .claude/skills/ im Projekt vorhanden ist, müssen die gleichen Skills zusätzlich unter .claude/skills/<skill-name>/SKILL.md liegen.
- AGENTS.md muss um die Datei AGENTS_ZUSATZ_SKILLS_ERGAENZUNG.md erweitert werden.
- Falls CLAUDE.md vorhanden ist, muss CLAUDE.md analog um CLAUDE_ZUSATZ_SKILLS_ERGAENZUNG.md erweitert werden.
- Bestehende Inhalte dürfen nicht gelöscht oder fachlich verändert werden.


Vereinfachung:
- Wenn die Datei scripts/install_zusatz_skills_prozessinventur_erp.py vorhanden ist, führe sie im Projektroot aus und prüfe danach das Ergebnis.
- Falls das Skript Warnungen ausgibt, behebe nur reine Installationsprobleme und berichte fachliche oder unklare Punkte als Hinweis.

Vorgehen:
1. Lies zuerst AGENTS.md, CLAUDE.md falls vorhanden, und die vorhandenen Skill-Verzeichnisse.
2. Prüfe, ob die vier Zusatz-Skills bereits existieren.
3. Kopiere fehlende Skillordner aus diesem Paket an die richtigen Zielorte:
   - .agents/skills/regel-gateway-pruefer/
   - .agents/skills/e2e-schnittstellen-pruefer/
   - .agents/skills/erp-fit-gap-pruefer/
   - .agents/skills/artefakt-konsistenz-pruefer/
4. Wenn .claude/skills/ vorhanden ist, kopiere die gleichen Ordner auch dorthin.
5. Erweitere AGENTS.md genau einmal um den Abschnitt aus AGENTS_ZUSATZ_SKILLS_ERGAENZUNG.md.
   - Wenn der Marker BEGIN ZUSATZ_SKILLS_PROZESSINVENTUR_ERP bereits vorhanden ist, nicht doppelt einfügen.
   - Wenn der Abschnitt bereits vorhanden, aber veraltet ist, ersetze nur den markierten Abschnitt.
6. Erweitere CLAUDE.md genauso, falls CLAUDE.md vorhanden ist.
7. Prüfe danach die Installation:
   - alle vier SKILL.md-Dateien existieren unter .agents/skills/
   - falls .claude/skills/ vorhanden ist, existieren sie auch dort
   - AGENTS.md enthält die verbindliche Skill-Reihenfolge
   - keine Pfade wie .agents/skills/.agents/skills/ wurden erzeugt
   - keine bestehenden Prozessinhalte wurden gelöscht
8. Führe, falls vorhanden, die Projektprüfung aus:
   - python scripts/check_project.py
   - npm test
   Wenn ein Befehl nicht existiert, notiere das nur als Hinweis und fahre fort.
9. Gib am Ende einen kurzen Bericht aus:
   - angelegte Dateien
   - geänderte Dateien
   - nicht ausgeführte Prüfungen
   - offene Hinweise

Wichtige Regeln:
- Keine fachlichen Inhalte erfinden.
- Keine Prozessdefinitionen, Regeln oder BPMN-Dateien verändern, außer es ist für die reine Installation nötig.
- Keine vorhandenen Skills überschreiben, wenn sie neuer oder manuell erweitert sind; bei Konflikt erst den Unterschied dokumentieren und nur eindeutig fehlende Inhalte ergänzen.
- Die Installation ist abgeschlossen, wenn AGENTS.md die neuen Skills verbindlich erwähnt und alle vier Skills im richtigen Ordner liegen.
