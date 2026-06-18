---
name: artefakt-konsistenz-pruefer
description: Prüft das Prozessinventur-Projekt auf Konsistenz zwischen Prozessinventur, Prozessdefinitionen, Regeln, BPMN-Modell-XML, Layout-XML, PDFs, Statusdateien, AGENTS.md, CLAUDE.md und Skill-Verzeichnissen. Nutze diesen Skill nach Migrationen, Transformationen und größeren Änderungen.
argument-hint: "<Scope optional: einkauf|lager|projekt|prozess-id>"
arguments:
  - scope
---

# Skill: Artefakt-Konsistenz-Prüfer

## Zweck

Dieser Skill verhindert, dass das Projekt fachlich gut wirkt, aber technisch oder organisatorisch auseinanderläuft.

Er prüft, ob IDs, Dateinamen, Statuswerte, Verweise, Prozessdefinitionen, Regeldateien, BPMN-Artefakte, Berichte, Skill-Verzeichnisse und Steuerdateien zueinander passen.

## Grundsatz

Die Quelle der Wahrheit ist nicht eine einzelne generierte Zeichnung, sondern die konsistente Kette:

```text
Inventurprozess
  -> Prozessdefinition
  -> Prozessregeldatei / übergreifende Regeln
  -> fachliche BPMN-Modell-XML
  -> Layout-/Optik-XML
  -> Diagramm / PDF / Bericht
  -> Statusdateien / Scorecard
```

Wenn ein abgeleitetes Artefakt von der Quelle abweicht, wird nicht die Quelle stillschweigend angepasst. Die Abweichung wird geklärt oder das abgeleitete Artefakt neu erzeugt.

## Wann dieser Skill anzuwenden ist

Der Skill ist verpflichtend anzuwenden:

- nach Installation neuer Skills
- nach größeren Migrationen
- nach Massenänderungen an Prozessdefinitionen oder Regeln
- nach Erzeugung oder Aktualisierung von BPMN-Artefakten
- vor einem Abschlussbericht
- vor der Meldung, dass ein Bereich mindestens 9,0 erreicht hat
- wenn Statusdateien, Scorecards oder Fortschrittsberichte geändert wurden
- wenn Dateien verschoben, umbenannt oder archiviert wurden

## Eingaben

Prüfe, soweit vorhanden:

- `AGENTS.md`
- `CLAUDE.md`
- `.agents/skills/`
- `.claude/skills/`
- `package.json`
- `scripts/`
- `prozessinventur/abteilungen/`
- `prozessinventur/prozessdefinitionen/`
- `prozessinventur/regeln/`
- `prozessinventur/bpmn/`
- `prozessinventur/state/`
- `prozessinventur/referenz/`
- `prozessinventur/templates/`
- `reports/`
- `commands/`

## Prüfkategorien

### 1. Skill- und Steuerdateien

Prüfe:

- existieren `AGENTS.md` und optional `CLAUDE.md`?
- sind Skill-Hinweise in AGENTS.md vorhanden?
- sind Claude- und Codex-Regeln nicht widersprüchlich?
- liegen Skills unter `.agents/skills/<skill-name>/SKILL.md`?
- gibt es versehentlich verschachtelte Pfade wie `.agents/skills/.agents/skills/...`?
- sind Skill-Namen konsistent geschrieben?
- sind alte oder doppelte Skill-Versionen archiviert oder eindeutig gekennzeichnet?

### 2. Prozess-ID- und Dateinamenkonsistenz

Prüfe:

- Datei-ID passt zu Frontmatter-ID
- ID passt zur Überschrift
- ID passt zum Abteilungsindex
- Prozessdefinition referenziert die richtige Inventurdatei
- Regeldatei referenziert die richtige Prozessdefinition
- keine doppelte Prozess-ID in unterschiedlichen Dateien
- keine fehlenden IDs in Sequenzen, die bewusst dokumentiert sein sollten

### 3. Statuskonsistenz

Prüfe:

- `inventur_status.json`
- `phase_status.json`
- `quality_scorecard.md`
- Fortschrittsnotizen
- Status in Prozessdateien
- Status in Prozessdefinitionen
- Status in Regeldateien

Typische Widersprüche:

- Einkauf als 100 % gemeldet, obwohl EK-020 offen ist
- Lager als transformiert gemeldet, obwohl Lagerinventur nicht begonnen wurde
- BPMN-Status `fertig`, obwohl Regel-Gate offen ist
- Score >= 9, aber harte Blocker offen
- Qualitätsbericht und Statusdatei nennen unterschiedliche Werte

### 4. Prozessdefinition und Regeldatei

Prüfe je Prozess:

- gibt es zu jeder Prozessdefinition eine Regeldatei?
- sind Gateway-IDs in Prozessdefinition und Regeldatei gleich?
- werden Regel-IDs nur verwendet, wenn sie existieren?
- sind Platzhalterregeln als offen markiert?
- sind übergreifende Regeln korrekt verlinkt?
- sind offene Fragen in beiden Artefakten konsistent?

### 5. BPMN-Artefakte

Wenn BPMN-Artefakte vorhanden sind, prüfe:

- Modell-XML enthält dieselben Kernelemente wie Prozessdefinition
- Layout-XML enthält keine fachlich abweichende Logik gegenüber Modell-XML
- alle Sequence-Flows referenzieren existierende Elemente
- Start- und End-Events stimmen mit Prozessdefinition überein
- Gateways stimmen mit Regeldatei überein
- Lanes stimmen mit Rollenliste überein
- Diagramm/PDF referenziert die richtige XML
- Zeichnungs-PDF enthaelt `Trigger`, `Input` und `Output`
- Beschreibungs-PDF enthaelt `Trigger`, `Input` und `Output`
- Beschreibungs-PDF basiert auf der richtigen Prozessdefinition

### 6. Links und Pfade

Prüfe:

- relative Links funktionieren plausibel
- referenzierte Dateien existieren
- keine verwaisten Artefakte ohne Quelle
- keine generierten Dateien ohne Statushinweis
- keine veralteten Pfade in Kommandos oder README-Dateien

### 7. Encoding und Plattformtauglichkeit

Prüfe:

- UTF-8 ohne Mojibake
- keine kaputten Umlaute
- keine Binärdateien als Textstatus
- Pfade möglichst ohne problematische Sonderzeichen, soweit steuerbar
- `.gitattributes` unterstützt Textnormalisierung
- ZIP- und Windows-Nutzung werden nicht durch falsche Pfadtrenner erschwert

## Bewertungsmodell

Bewerte von 0 bis 10:

| Kriterium | Gewicht |
|---|---:|
| Skill- und Steuerdateien korrekt | 15 % |
| ID-, Dateinamen- und Linkkonsistenz | 20 % |
| Statusdateien und Scorecards widerspruchsfrei | 20 % |
| Prozessdefinitionen und Regeln synchron | 20 % |
| BPMN-Artefakte aus Quellen ableitbar und nicht widersprüchlich | 15 % |
| Encoding, Archivierung und Plattformtauglichkeit | 10 % |

Mindestscore für Projektfreigabe: **9,0/10**.

Unter 9,0 darf kein Abschlussbericht behaupten, dass die Migration oder Qualitätsanhebung vollständig abgeschlossen ist.

## Ausgabeformat

```markdown
# Artefakt-Konsistenzprüfung <Scope>

## Ergebnis
- Score: x,x/10
- Status: freigegeben | nacharbeiten | blockiert

## Harte Blocker
| Fundstelle | Problem | Betroffene Artefakte | Korrektur |
|---|---|---|---|

## Warnungen
| Fundstelle | Problem | Empfehlung |
|---|---|---|

## Geprüfte Artefaktkette
| Prozess-ID | Inventur | Definition | Regeln | Modell-XML | Layout-XML | Diagramm/PDF | Status |
|---|---|---|---|---|---|---|---|

## Durchgeführte Korrekturen
- ...

## Nicht automatisch korrigierte Punkte
- ...
```

## Reparaturregeln

Automatisch erlaubt:

- Links korrigieren, wenn Ziel eindeutig ist
- fehlende Indexeinträge ergänzen, wenn Datei eindeutig ist
- Statuswidersprüche als Warnung markieren
- alte Artefakte in Archiv verschieben, wenn Projektregeln dies erlauben
- Encoding-Probleme in Textdateien bereinigen, wenn Inhalt eindeutig rekonstruierbar ist
- Skill-Pfade korrigieren, wenn falsche Verschachtelung eindeutig ist

Nicht automatisch erlaubt:

- fachliche Prozesslogik ändern
- offene Fragen als geklärt markieren
- Regeln erfinden
- Score erhöhen, ohne Prüfnachweis
- BPMN-Artefakte als Quelle nutzen, um widersprechende Prozessdefinitionen umzuschreiben

## Zusammenspiel mit anderen Skills

- Nach `md-bpmn-faehigkeitspruefer`: Prüfen, ob Gate-Status in Prozessdefinition und Statusdateien übernommen wurde.
- Nach `regel-gateway-pruefer`: Prüfen, ob Regeldatei und Gateway-Tabelle synchron sind.
- Nach `e2e-schnittstellen-pruefer`: Prüfen, ob Vor-/Folgeprozess-Links und Übergaben in betroffenen Dateien konsistent sind.
- Nach `erp-fit-gap-pruefer`: Prüfen, ob ERP-Anforderungen mit Quelle und Status dokumentiert sind.
- Nach `bpmn-optik-pruefer`: Prüfen, ob Optikscore und Diagrammstatus korrekt eingetragen wurden.
- Nach `bpmn-rueckfuehrungs-pruefer`: Pruefen, ob die Korrektur auf der richtigen Ursprungsebene dokumentiert wurde und alle nachgelagerten Artefakte neu erzeugt oder bewusst als offen markiert wurden.
