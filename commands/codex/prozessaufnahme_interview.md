# Codex-Befehl: Prozessaufnahme-Interview durchführen

Nutze den Skill `prozessaufnahme-interviewer`.

## Ziel

Nimm den folgenden Prozess vollständig auf oder prüfe eine vorhandene Aufnahme:

- Prozess-ID: `<PROZESS_ID>`
- Prozessname: `<PROZESSNAME>`
- Prozessdatei: `<PROZESS_DATEI>`
- Regeldatei: `<REGEL_DATEI>`

## Vorgehen

1. Lies AGENTS.md und die Skill-Datei `.agents/skills/prozessaufnahme-interviewer/SKILL.md`.
2. Prüfe vorhandene Prozessdefinitionen, Regeln, Glossar und Statusdateien.
3. Ergänze keine fachlichen Informationen, die nicht belegt sind.
4. Markiere fehlende Informationen als offene Fragen.
5. Prüfe insbesondere:
   - Trigger
   - Endzustand
   - Rollen
   - Inputs und Outputs
   - Aktivitäten
   - Entscheidungen und Gateways
   - Entscheidungsregeln
   - Ausnahmen
   - Eskalationen
   - Schleifen
   - Systeme und Datenobjekte
   - Dokumente und DMS
   - ERP-Fit-Gap-Hinweise
6. Erzeuge keine BPMN und keine XML, wenn die Aufnahme nicht mindestens 9,0/10 erreicht.

## Ergebnis

Erzeuge oder aktualisiere einen Prozessaufnahmebericht nach dem Template:

`templates/prozessaufnahmebericht.md`

Bewerte:

- Aufnahmevollständigkeit
- BPMN-Vorbereitung
- Regel-/Gateway-Reife
- ERP-Relevanz
- Gesamtstatus

Anschließend darf der Skill `md-bpmn-faehigkeitspruefer` angewendet werden, wenn keine harten Blocker offen sind.
