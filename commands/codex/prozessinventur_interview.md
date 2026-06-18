# Codex-Befehl: Prozessinventur-Interview durchführen

Nutze den Skill `prozessinventur-interviewer`.

## Ziel

Erstelle oder aktualisiere die Prozessinventur für:

- Bereich: `<BEREICH>`
- vorhandene Inventurdatei: `<INVENTUR_DATEI>`
- gewünschter Ergebnisordner: `<ERGEBNIS_ORDNER>`

## Vorgehen

1. Lies AGENTS.md und die Skill-Datei `.agents/skills/prozessinventur-interviewer/SKILL.md`.
2. Prüfe vorhandene Prozesslisten, Statusdateien und Prozessdefinitionen.
3. Ermittle Prozesskandidaten, bestätigte Prozesse und Inventurlücken.
4. Trenne Prozessinventur strikt von Prozessaufnahme.
5. Erzeuge keine BPMN und keine XML.
6. Dokumentiere offene Inventurfragen statt Informationen zu erfinden.
7. Aktualisiere nur Dateien, wenn die Änderung durch vorhandene Informationen belegt ist.

## Ergebnis

Erzeuge einen Prozessinventurbericht nach dem Template:

`templates/prozessinventurbericht.md`

Bewerte:

- Vollständigkeit Prozesslandschaft
- Abgrenzung und Owner
- E2E-/Schnittstellenabdeckung
- ERP-Relevanz
- Priorisierung
- Gesamtbewertung

Mindestziel: 9,0/10 für eine belastbare Inventur.
