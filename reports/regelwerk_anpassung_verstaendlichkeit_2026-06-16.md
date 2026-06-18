# Regelwerk-Anpassung Verstaendlichkeit

Stand: 2026-06-16

## Ergebnis

Das Regelwerk wurde auf die neue Verstaendlichkeitsanforderung angepasst:
Prozess-, Regel- und PDF-Beschreibungen muessen so geschrieben sein, dass
fachkundige Dritte sie ohne internes Boening- oder Navision-Vorwissen verstehen
koennen.

## Verankerte Regeln

- Interne Kuerzel, ERP-Begriffe, Haken/Feldnamen, Zeitraumcodes und
  Sonderlogik muessen direkt erklaert werden.
- Ungeklaerte Begriffe duerfen nicht geraten werden, sondern sind als offene
  Begriffsklaerung zu dokumentieren.
- Offene Punkte werden getrennt in echte offene Fragen, bereits entschiedene
  oder bewusst abgegrenzte Punkte und Themen fuer die spaetere Regeldatenbank.
- Eine Zeichnung mit Beschreibung bedeutet nur `bpmn_geprueft`, nicht
  automatisch `erp_relevant_geprueft` oder `freigegeben`.
- Vor BPMN-Erzeugung ist die externe Verstaendlichkeit nun Teil des
  `md-bpmn-faehigkeitspruefer`-Gates.
- Zeichnungs-PDF und Beschreibungs-PDF muessen jeweils `Trigger`, `Input`
  und `Output` sichtbar enthalten. Fehlt einer dieser drei Punkte, gilt das
  Prozesspaket nicht als `bpmn_geprueft`.

## Angepasste Regelorte

- `AGENTS.md`
- `CLAUDE.md`
- `prozessinventur/referenz/bpmn_konventionen.md`
- `prozessinventur/templates/prozess_definition_template.md`
- `prozessinventur/templates/prozessregel_template.md`
- `prozessinventur/templates/uebergreifende_regel_template.md`
- `prozessinventur/templates/regelinterview_template.md`
- `prozessinventur/templates/erp_regelblatt_template.md`
- `.agents/skills/md-bpmn-faehigkeitspruefer/SKILL.md`
- `.claude/skills/md-bpmn-faehigkeitspruefer/SKILL.md`
- `.agents/skills/artefakt-konsistenz-pruefer/SKILL.md`
- `.claude/skills/artefakt-konsistenz-pruefer/SKILL.md`
- `.agents/skills/regel-gateway-pruefer/SKILL.md`
- `.claude/skills/regel-gateway-pruefer/SKILL.md`
- `prozessinventur/state/phase_status.json`

## Konsistenzhinweis

Die in `CLAUDE.md` genannten Skills `md-bpmn-faehigkeitspruefer` und
`bpmn-optik-pruefer` liegen jetzt auch unter `.claude/skills/`.
