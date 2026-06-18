---
name: regel-gateway-pruefer
description: Prüft, ob Entscheidungen, Gateways und Regelverweise in Prozessdefinitionen fachlich tragfähig, BPMN-fähig und widerspruchsfrei sind. Nutze diesen Skill vor jeder BPMN-XML- oder Diagrammerzeugung, sobald Gateways, Freigaben, Ausnahmen, Eskalationen oder Regeldateien betroffen sind.
argument-hint: "<Prozess-ID oder Pfad zur Prozessdefinition>"
arguments:
  - prozess
---

# Skill: Regel- und Gateway-Prüfer

## Zweck

Dieser Skill verhindert, dass aus unklaren Entscheidungen scheinbar saubere BPMN-Gateways entstehen.

Er prüft Prozessdefinitionen und zugehörige Regeldateien darauf, ob alle Entscheidungspunkte fachlich so beschrieben sind, dass sie als BPMN-Gateway, Ereignis, Ausnahme- oder Eskalationspfad modelliert werden dürfen.

## Grundsatz

Ein Gateway ist nur zulässig, wenn die fachliche Entscheidungsfrage, alle Ausgänge, die Bedingungen je Ausgang, die verantwortliche Rolle und die relevante Datenbasis eindeutig bekannt oder als bewusst einfache Ja/Nein-Logik bestätigt sind.

Unklare Formulierungen wie `prüfen`, `klären`, `abstimmen`, `freigeben`, `bewerten`, `kontrollieren` oder `entscheiden` reichen nicht aus. Es muss klar sein, **was** geprüft wird, **durch wen**, **nach welcher Regel**, **mit welcher Datenbasis** und **mit welcher Ablaufwirkung**.

## Wann dieser Skill anzuwenden ist

Der Skill ist verpflichtend anzuwenden:

- vor jeder fachlichen BPMN-XML-Erzeugung
- vor jeder Layout-/Optik-XML-Erzeugung
- vor jeder BPMN-Zeichnung, wenn Gateways enthalten sind
- nach Änderungen an Prozessregeln
- nach Änderungen an Gateway-Tabellen in Prozessdefinitionen
- bei Massenmigration von Markdown-Prozessen in BPMN
- wenn eine Prozessbeschreibung Wörter wie `Freigabe`, `Entscheidung`, `Prüfung`, `Ausnahme`, `Eskalation`, `Sonderfall`, `Abweichung`, `Storno`, `Priorisierung`, `Lieferant wählen`, `Menge festlegen`, `Reservierung`, `Sperre`, `Chargen`, `Seriennummer` oder `Reklamation` enthält

## Eingaben

Prüfe mindestens:

1. `AGENTS.md`
2. die Prozessdefinitionsdatei, z. B. `prozessinventur/prozessdefinitionen/einkauf/EK-001-...md`
3. die zugehörige Regeldatei, z. B. `prozessinventur/regeln/prozessregeln/einkauf/EK-001-regeln.md`
4. relevante übergreifende Regeln unter `prozessinventur/regeln/uebergreifend/`
5. `prozessinventur/referenz/bpmn_konventionen.md`
6. `prozessinventur/referenz/glossar.md`
7. vorhandene BPMN-XML nur als abgeleitetes Prüfobjekt, nicht als Quelle der Wahrheit

## Harte Blocker

Keine BPMN-XML und keine BPMN-Zeichnung erzeugen, wenn einer dieser Punkte zutrifft:

- ein Gateway hat keine eindeutige Entscheidungsfrage
- ein Gateway hat nur einen Ausgang oder unbeschriftete Ausgänge
- ein Gateway-Ausgang hat keine Bedingung, kein Label und keinen erkennbaren Default-Pfad
- eine fachlich relevante Entscheidung verweist nur auf eine Platzhalterregel
- die Regeldatei enthält zu einem Gateway nur leere Tabellenzeilen
- die Datenbasis für eine Entscheidung ist unbekannt
- die verantwortliche Rolle für eine Entscheidung ist unbekannt
- es ist unklar, was bei fehlenden, falschen oder widersprüchlichen Daten passiert
- Ausnahme- oder Eskalationspfade werden erwähnt, aber nicht modellierbar beschrieben
- ein Gateway vermischt mehrere unabhängige Entscheidungen in einer Frage
- Regeln widersprechen sich zwischen Prozessdefinition, Regeldatei und Glossar

## Prüfschritte

### 1. Gateway-Inventar erstellen

Ermittle alle Entscheidungspunkte aus:

- Abschnitt `Entscheidungen und Gateways`
- Abschnitt `Aktivitaeten`
- Abschnitt `Varianten, Ausnahmen und Eskalationen`
- Abschnitt `BPMN-Elemente`
- Abschnitt `BPMN-Flows`
- Regeldatei
- Freitext, falls dort Entscheidungen versteckt sind

Erzeuge intern eine Liste:

| Gateway-ID | Entscheidungsfrage | Quelle | Rolle | Regel-Refs | Ausgänge | Status |
|---|---|---|---|---|---|---|

### 2. Entscheidungsfrage prüfen

Eine gute Entscheidungsfrage ist:

- eindeutig
- als Frage formulierbar
- nicht doppelt oder mehrdeutig
- fachlich prüfbar
- für BPMN als XOR, OR, AND oder ereignisbasiertes Gateway einordenbar

Gute Beispiele:

- `Bestellvorschlag relevant?`
- `Angebot vollständig?`
- `Preis innerhalb Freigabegrenze?`
- `Liefertermin akzeptabel?`
- `Material ausreichend verfügbar?`
- `Seriennummernpflichtiger Artikel?`
- `Kundendaten vollständig?`

Schlechte Beispiele:

- `Angebot prüfen`
- `Menge klären`
- `Lieferant abstimmen`
- `Freigabe durchführen`
- `Daten kontrollieren`

### 3. Gateway-Typ bestimmen

Prüfe, welcher Typ fachlich passt:

- **XOR**: genau ein Pfad wird gewählt
- **OR**: ein oder mehrere Pfade können gelten
- **AND**: parallele Pfade laufen gleichzeitig
- **Event-basiert**: der Folgepfad hängt von einem eintretenden Ereignis ab, z. B. Antwort, Fristablauf oder Nachricht

Wenn der Typ nicht eindeutig bestimmbar ist, ist das Gateway nicht BPMN-fähig.

### 4. Ausgangspfade prüfen

Jeder Ausgang braucht:

- ein kurzes Label
- eine fachliche Bedingung
- ein Ziel im Prozess
- eine Datenbasis oder ein Ereignis
- bei Bedarf einen Default-/Sonst-Pfad
- eine Regelreferenz, falls die Bedingung nicht trivial ist

Prüfe insbesondere:

- Sind Ja/Nein-Pfade vollständig?
- Gibt es einen Pfad für `Daten fehlen`?
- Gibt es einen Pfad für `nicht entscheidbar`?
- Gibt es Eskalation bei Fristüberschreitung?
- Gibt es Abbruch oder Rücksprung?
- Wird nach einem Split wieder zusammengeführt, falls fachlich erforderlich?

### 5. Regeldatei prüfen

Jede relevante Regelzeile muss mindestens enthalten:

- Regel-ID
- BPMN-Bezug
- Bedingung oder Auslöser
- Entscheidung oder Logik
- Datenbasis
- Owner
- Ergebnis im Prozess
- Ausnahme oder Fehlerfall
- Status

Zusaetzlich muss die Regelbeschreibung fuer fachkundige Dritte ohne internes
Boening- oder Navision-Vorwissen verstaendlich sein. Interne Kuerzel,
Systembegriffe, Haken/Feldnamen, Zeitraumcodes und ERP-Sonderlogik muessen
direkt erklaert werden, z. B. `0M bis 6M`, `Allzeitbedarf`,
`Anfragehaken`, `Sendehaken`, `Reservierung`, `Rahmenmenge`,
`Brokerbezug`, `MOQ`, `VPE`. Ungeklaerte Begriffe sind als offene
Begriffsklaerung zu dokumentieren.

Eine Regel ist nicht ausreichend, wenn nur Platzhalter vorhanden sind wie:

- `offen`
- `tbd`
- `noch klären`
- leere Tabellenzellen
- nur Wiederholung des Gateway-Namens ohne Logik
- interne Kuerzel oder ERP-Begriffe ohne erklaerte Bedeutung

### 6. Typische ERP-kritische Entscheidungen besonders prüfen

In diesem Projekt sind besonders kritisch:

- Material wird reserviert oder nicht reserviert
- Reservierung wird manuell, automatisch oder nachts erzeugt
- Lieferant wird bevorzugt, gesperrt oder neu qualifiziert
- Hersteller-/Lieferantenmatrix wird angewendet
- Sicherheitsbestand wird gesetzt oder geändert
- Seriennummer oder Charge ist erforderlich
- Artikel wird gesperrt, ersetzt oder für LTB disponiert
- Refit-, Aftersales- oder Projektauftrag hat Priorität
- Kundendaten sind vollständig oder fehlen
- Dokument muss im DMS abgelegt oder referenziert werden
- Kostenrechnungsrelevanz entsteht
- Projektbezug oder Gerätebezug entscheidet den Folgepfad

Diese Entscheidungen dürfen nicht als allgemeine Freitextprüfung stehen bleiben.

## Bewertungsmodell

Bewerte von 0 bis 10:

| Kriterium | Gewicht |
|---|---:|
| Gateway-Fragen eindeutig und atomar | 20 % |
| Ausgänge vollständig und beschriftet | 20 % |
| Regelverweise belastbar und nicht nur Platzhalter | 20 % |
| Rollen, Datenbasis und Owner klar | 15 % |
| Ausnahmen, Rücksprünge und Eskalationen modellierbar | 15 % |
| Konsistenz zwischen Prozessdefinition und Regeldatei | 10 % |

Mindestscore für BPMN-Erzeugung: **9,0/10**.

Unter 9,0 ist der Status `blockiert` oder `nacharbeiten`. Es darf keine neue BPMN-XML und keine neue Zeichnung erzeugt werden.

## Ausgabeformat

Gib immer einen kurzen Prüfbericht aus:

```markdown
# Regel- und Gateway-Prüfung <Prozess-ID>

## Ergebnis
- Score: x,x/10
- Status: freigegeben | nacharbeiten | blockiert
- BPMN-Erzeugung erlaubt: ja/nein

## Blocker
| ID | Fundstelle | Problem | Erforderliche Klärung |
|---|---|---|---|

## Hinweise
| ID | Fundstelle | Hinweis | Empfehlung |
|---|---|---|---|

## Gateway-Matrix
| Gateway-ID | Frage | Typ | Ausgänge vollständig? | Regel-Refs belastbar? | Status |
|---|---|---|---|---|---|

## Nächste beste Interviewfragen
1. ...
2. ...
```

## Reparaturregeln

Wenn Informationen fehlen:

- Nicht raten.
- Keine Scheingateways erzeugen.
- Fehlende Regel als offene Frage dokumentieren.
- Prozessdefinition und Regeldatei nur mit explizit markierten offenen Punkten ergänzen.
- Bei klaren formalen Fehlern darfst du Struktur, IDs, Tabellen und Verweise korrigieren.
- Fachliche Inhalte nur ändern, wenn sie aus bestehenden Projektquellen eindeutig ableitbar sind.

## Zusammenspiel mit anderen Skills

- Vorher: `md-bpmn-faehigkeitspruefer`, wenn aus Markdown BPMN erzeugt werden soll.
- Danach: `bpmn-optik-pruefer`, wenn Layout-XML oder Diagramm erzeugt wurde.
- Parallel: `artefakt-konsistenz-pruefer`, wenn Prozessdefinition, Regeldatei, XML und Statusdateien synchronisiert werden müssen.
