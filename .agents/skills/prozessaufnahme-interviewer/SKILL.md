---
name: prozessaufnahme-interviewer
description: Führt die detaillierte Aufnahme eines einzelnen Prozesses durch und stellt sicher, dass die Markdown-Prozessbeschreibung alle Informationen für BPMN, Regeln, ERP-Fit-Gap, Schnittstellen, XML-Erzeugung und spätere Rückführungsprüfung enthält. Nutze diesen Skill nach der Prozessinventur und vor der BPMN-Fähigkeitsprüfung.
argument-hint: "<Prozess-ID, Prozessname oder Pfad zur Prozessdefinition>"
arguments:
  - prozess
---

# Skill: Prozessaufnahme-Interviewer

## Zweck

Dieser Skill dient der vollständigen Aufnahme eines einzelnen Prozesses. Er beantwortet die Frage:

> Ist der Prozess so beschrieben, dass daraus belastbare Regeln, fachliche XML, BPMN-XML, BPMN-Zeichnungen, ERP-Anforderungen und offene Klärfragen abgeleitet werden können?

Der Skill ist die verbindliche Vorstufe vor `md-bpmn-faehigkeitspruefer`, `regel-gateway-pruefer`, `e2e-schnittstellen-pruefer`, `erp-fit-gap-pruefer` und jeder BPMN-Erzeugung.

## Grundsatz

Ein Prozess ist erst aufnahmefähig, wenn nicht nur die Tätigkeiten bekannt sind, sondern auch Start, Ende, Rollen, Inputs, Outputs, Systeme, Datenobjekte, Entscheidungen, Regeln, Ausnahmen, Schleifen, Eskalationen, Vor-/Folgeprozesse und offene Fragen dokumentiert sind.

Der Skill darf fehlende Informationen nicht erfinden. Wenn Informationen fehlen, werden gezielte Nachfragen und offene Punkte dokumentiert. Eine niedrigere Bewertung ist besser als scheinbare Vollständigkeit.

## Wann dieser Skill anzuwenden ist

Der Skill ist verpflichtend anzuwenden:

- nach der Prozessinventur für jeden priorisierten Einzelprozess
- vor jeder neuen Markdown-Prozessdefinition
- vor der Bewertung einer bestehenden Prozessdefinition als BPMN-fähig
- wenn ein vorhandener Prozess fachlich erweitert oder korrigiert wird
- wenn aus einem Prozess ERP-Anforderungen, DMS-Anforderungen, CRM-Anforderungen, Kostenrechnungsanforderungen oder Projektmanagementanforderungen abgeleitet werden sollen
- wenn Gateways, Rücksprünge, Ausnahmen, Nachrichtenflüsse oder Datenobjekte im Prozess vorkommen
- wenn ein Prozess später als BPMN, XML, SVG, PNG oder PDF ausgegeben werden soll

## Eingaben

Prüfe, soweit vorhanden:

1. `AGENTS.md`
2. Prozessinventurbericht oder Prozessliste
3. vorhandene Markdown-Prozessdefinition
4. zugehörige Regeldatei
5. Glossar und BPMN-Konventionen
6. vorhandene Statusdateien
7. vorhandene BPMN-/XML-Dateien nur als abgeleitete Prüfobjekte
8. strategische Ziele und ERP-Zielbild
9. bekannte Rollen, Systeme, Dokumente und Schnittstellen

## Interviewprinzip

Der Interviewer arbeitet in zwei Phasen:

1. **Freie Erzählung zulassen**: Der Mitarbeiter beschreibt den Ablauf möglichst natürlich.
2. **Systematisch Lücken schließen**: Danach prüft der Skill alle Pflichtfelder und stellt gezielte Nachfragen.

Der Interviewer soll nicht sofort in BPMN denken, aber alle Informationen so erheben, dass BPMN später möglich wird.

## Pflichtinformationen

### 1. Metadaten

Erfasse:

- Prozess-ID
- Prozessname
- Abteilung / Bereich
- Prozess-Owner
- ausführende Rollen
- Prozessziel
- Scope / Nicht-Scope
- Ist-Prozess oder Sollprozess
- Version / Datum / Quelle
- Reifegrad der Aufnahme

### 2. Start und Ende

Erfasse mindestens:

- fachlicher Trigger
- auslösendes Ereignis oder Eingangsdokument
- Startrolle oder Startsystem
- Vorprozess
- reguläres Ende
- mögliche alternative Enden
- Abbruchende, falls relevant
- Folgeprozess oder Übergabe

Blocker:

- kein BPMN, wenn Trigger fehlt
- kein BPMN, wenn Ende unklar ist
- kein BPMN, wenn Start und Ende nur implizit im Text stehen

### 3. Rollen und Verantwortlichkeiten

Erfasse:

- ausführende Rolle je Aktivität
- Entscheidungsrolle je Gateway
- fachlicher Owner
- beteiligte Abteilungen
- externe Partner wie Kunde, Lieferant, Systemintegrator, Dienstleister
- Systemrollen wie ERP, DMS, CRM, Excel, Outlook, Lieferantenportal
- Vertretung oder Eskalationsrolle, falls relevant

Nachfragen:

- Wer macht diesen Schritt konkret?
- Wer entscheidet?
- Wer liefert die Information?
- Wer erhält das Ergebnis?
- Wer darf freigeben?
- Wer wird informiert?

### 4. Inputs und Outputs

Je Prozess und nach Möglichkeit je Aktivität erfassen:

- benötigte Informationen
- Dokumente
- ERP-Datensätze
- Artikel, Geräte, Stücklisten, Seriennummern, Chargen
- Kundendaten
- Lieferantendaten
- Projekt-/Auftragsdaten
- erzeugte Dokumente
- Buchungen
- Statusänderungen
- Rückmeldungen

Blocker:

- kein BPMN, wenn wichtige Inputs oder Outputs fehlen und dadurch Aktivitäten unverständlich bleiben

### 5. Aktivitäten

Jede Aktivität muss möglichst enthalten:

| Feld | Pflicht |
|---|---:|
| Aktivitäts-ID | ja |
| Aktivitätsname | ja |
| ausführende Rolle | ja |
| Zweck / Ergebnis | ja |
| Input | empfohlen |
| Output | empfohlen |
| System | empfohlen |
| Regelbezug | bei Entscheidung ja |
| Ausnahmebezug | bei Sonderfall ja |

Gute Aktivitätsnamen:

- `Bedarf prüfen`
- `Angebot beim Lieferanten anfragen`
- `Liefertermin bewerten`
- `Bestellung freigeben`
- `Kundendaten für Gerätekonfiguration anfordern`

Schlechte Aktivitätsnamen:

- `Prüfung`
- `Klären`
- `Abstimmen`
- `Excel`
- `Info`

### 6. Entscheidungen und Gateways

Jede Entscheidung braucht:

- Entscheidungsfrage
- Gateway-Typ, falls erkennbar: XOR, OR, AND, ereignisbasiert
- verantwortliche Rolle
- Datenbasis
- Regel-ID oder Regelbeschreibung
- alle Ausgänge
- Bedingung je Ausgang
- Ziel je Ausgang
- Default-/Sonst-Pfad, falls erforderlich
- Umgang mit fehlenden oder widersprüchlichen Informationen

Nachfragen bei Formulierungen wie:

- `prüfen`
- `entscheiden`
- `klären`
- `freigeben`
- `bewerten`
- `abstimmen`
- `kontrollieren`
- `Priorität festlegen`
- `Lieferant auswählen`
- `Menge festlegen`

Pflichtfragen:

- Was genau wird geprüft?
- Nach welchen Kriterien?
- Wer entscheidet?
- Welche Daten werden verwendet?
- Welche Ergebnisse sind möglich?
- Was passiert bei Ja?
- Was passiert bei Nein?
- Was passiert, wenn Informationen fehlen?
- Gibt es einen Rücksprung, eine Eskalation oder einen Abbruch?

### 7. Ausnahmen, Varianten und Eskalationen

Erfasse:

- fehlende Kundendaten
- fehlende Lieferantenantwort
- Preisabweichung
- Terminabweichung
- Fehlteil
- nicht verfügbarer Artikel
- gesperrter Lieferant
- gesperrter Artikel
- Qualitätsproblem
- Reklamation
- Expressfall
- manuelle Sonderfreigabe
- Systemausfall
- unvollständige Dokumente
- widersprüchliche Daten

Je Ausnahme erfassen:

- Auslöser
- Erkennung
- verantwortliche Rolle
- Folgepfad
- Rücksprung oder Abbruch
- Eskalationsfrist
- Dokumentation

### 8. Schleifen und Rücksprünge

Der Skill muss gezielt nach Rückfragen und Wiederholungen fragen:

- Wird auf Antwort gewartet?
- Wird erinnert oder gemahnt?
- Wird der Prozess nach Korrektur fortgesetzt?
- Gibt es erneute Prüfung nach Nachlieferung von Daten?
- Gibt es eine maximale Anzahl von Rückläufen?
- Wann wird eskaliert oder abgebrochen?

### 9. Systeme und Datenobjekte

Erfasse:

- ERP-System
- Excel
- Outlook
- DMS
- CRM
- Projektmanagementsystem
- Lieferantenportal
- Produktionssysteme
- SMD-relevante Tools
- Geräteprogrammier-/Konfigurationsdaten
- Schnittstellen und Medienbrüche

Je System möglichst erfassen:

- wird gelesen oder geschrieben?
- welcher Datensatz wird erzeugt/geändert?
- welche Rolle bedient das System?
- ist der Schritt manuell, teilautomatisch oder automatisch?
- besteht ERP-Ablöse- oder Sollprozessrelevanz?

### 10. Dokumente und DMS

Erfasse:

- eingehende Dokumente
- erzeugte Dokumente
- Vorlagen
- Prüfprotokolle
- Lieferantendokumente
- Kundendokumente
- Geräte-/Projektunterlagen
- Ablageort
- Versionierung
- Freigabe
- Aufbewahrung
- DMS-Anforderung

### 11. ERP-Fit-Gap und strategische Relevanz

Bei jedem Prozess mindestens grob erfassen:

- heutige ERP-Unterstützung
- manuelle Nebenlösungen
- Medienbrüche
- Soll-Unterstützung in neuer ERP
- DMS-Bezug
- CRM-Bezug
- Projektmanagement-Bezug
- Kostenrechnungsbezug
- Materialreservierung
- Chargen-/Seriennummernbezug
- Geräteumsatz vs. Dienstleistungsprojekt
- Aftersales-/Refit-Relevanz
- Systemintegrator-Relevanz
- Automatisierungspotenzial

## Domänenspezifische Pflichtnachfragen

In diesem Projekt muss bei relevanten Prozessen geprüft werden:

- Wird Material reserviert? Wenn ja, wann, durch wen und für welchen Bedarf?
- Gibt es Seriennummern- oder Chargenpflicht?
- Entsteht ein Projektbezug oder Gerätebezug?
- Werden Kundendaten benötigt, bevor konfiguriert oder programmiert werden kann?
- Ist ein Refit-, Aftersales- oder Servicefall betroffen?
- Wird der Prozess künftig von Systemintegratoren beeinflusst?
- Entsteht eine DMS-Ablage oder Dokumentenfreigabe?
- Entsteht eine Kostenrechnungsinformation?
- Ist CRM für Anfrage, Kunde, Opportunity oder Aftersales relevant?
- Gibt es SMD-Fertigungsbezug, Stücklistenbezug oder Produktionsübergabe?

## Harte Blocker

Eine Prozessaufnahme darf nicht als BPMN-fähig oder 9plus-fähig bewertet werden, wenn:

- Trigger fehlt
- Endzustand fehlt
- Prozessziel unklar ist
- Rollen für wesentliche Aktivitäten fehlen
- Entscheidungen ohne Kriterien oder Ausgänge beschrieben sind
- Ausnahmen und Rücksprünge offensichtlich relevant sind, aber fehlen
- wichtige Inputs oder Outputs fehlen
- System-/Datenübergaben unklar sind
- Vor-/Folgeprozess unklar ist, obwohl eine Übergabe stattfindet
- Regeldateien oder Gateway-Regeln nur Platzhalter enthalten
- offene Fragen nicht dokumentiert sind
- fachliche Informationen aus der BPMN-Zeichnung rückwärts erfunden werden

## Bewertungsmodell

Bewerte von 0 bis 10:

| Kriterium | Gewicht |
|---|---:|
| Prozessziel, Scope, Trigger und Ende klar | 15 % |
| Aktivitäten vollständig, rollen- und ergebnisorientiert | 15 % |
| Entscheidungen, Gateways und Regeln modellierbar | 20 % |
| Inputs, Outputs, Datenobjekte und Dokumente klar | 15 % |
| Ausnahmen, Schleifen und Eskalationen erfasst | 15 % |
| Systeme, Schnittstellen und E2E-Übergaben klar | 10 % |
| ERP-/DMS-/CRM-/Kostenrechnungs-/Projektmanagement-Relevanz erfasst | 5 % |
| Offene Fragen transparent und priorisiert | 5 % |

Mindestscore für `aufnahme vollständig`: **9,0/10**.

Mindestscore für anschließende BPMN-Fähigkeitsprüfung: **9,0/10** im nachgelagerten Skill `md-bpmn-faehigkeitspruefer`.

## Ausgabeformat

Der Skill liefert vorzugsweise:

```markdown
# Prozessaufnahmebericht

## Prozess
- Prozess-ID:
- Prozessname:
- Bereich:
- Prozess-Owner:
- Interviewte Rollen:
- Datum:
- Quelle:

## Kurzbeschreibung

## Scope
### Im Scope
### Nicht im Scope

## Start und Ende
- Trigger:
- Startrolle/Startsystem:
- Vorprozess:
- reguläres Ende:
- alternative Enden:
- Folgeprozess:

## Rollen
| Rolle | Verantwortung | Aktivitäten | Entscheidungen | Bemerkung |
|---|---|---|---|---|

## Inputs und Outputs
| Objekt | Typ | Quelle | Ziel | System/Dokument | Pflicht? |
|---|---|---|---|---|---|

## Aktivitäten
| ID | Aktivität | Rolle | Input | Output | System | Regel-/Gateway-Bezug |
|---|---|---|---|---|---|---|

## Entscheidungen und Gateways
| Gateway-ID | Frage | Typ | Rolle | Datenbasis | Ausgänge | Regel-ID | Status |
|---|---|---|---|---|---|---|---|

## Varianten, Ausnahmen und Eskalationen
| ID | Auslöser | Beschreibung | Rolle | Folgepfad | Rücksprung/Eskalation | Status |
|---|---|---|---|---|---|---|

## Systeme und Datenobjekte
| System | Nutzung | Lesen/Schreiben | Datenobjekt | Medienbruch | Sollrelevanz |
|---|---|---|---|---|---|

## Dokumente und DMS
| Dokument | Eingang/Ausgang | Ablage | Version/Freigabe | DMS-Relevanz |
|---|---|---|---|---|

## ERP-Fit-Gap-Hinweise
| Thema | Ist-Zustand | Problem/Risiko | Soll-Hinweis | Priorität |
|---|---|---|---|---|

## BPMN-Vorprüfung
- Start modellierbar: ja/nein
- Ende modellierbar: ja/nein
- Rollen/Lanes modellierbar: ja/nein
- Gateways modellierbar: ja/nein
- Ausnahmen modellierbar: ja/nein
- Datenobjekte modellierbar: ja/nein
- Nachrichtenflüsse modellierbar: ja/nein
- Reifegrad: x/10

## Offene Fragen
| Frage | Grund | Betroffene BPMN-/ERP-Stelle | Risiko | Priorität | Ansprechpartner |
|---|---|---|---|---|---|

## Bewertung
- Aufnahmevollständigkeit: x/10
- BPMN-Vorbereitung: x/10
- Regel-/Gateway-Reife: x/10
- ERP-Relevanz erfasst: x/10
- Gesamt: x/10
- Status: vollständig / nacharbeiten / blockiert
```

## Folgeaktionen

Nach Abschluss des Skills:

1. Markdown-Prozessdefinition erstellen oder aktualisieren.
2. Offene Fragen sauber dokumentieren.
3. Zugehörige Regeldatei anlegen oder aktualisieren.
4. `md-bpmn-faehigkeitspruefer` anwenden.
5. Danach `regel-gateway-pruefer`, `e2e-schnittstellen-pruefer`, `erp-fit-gap-pruefer` und `artefakt-konsistenz-pruefer` anwenden.
6. Erst nach bestandenen Gates fachliche XML und BPMN erzeugen.

## Verbotene Abkürzungen

- Keine fehlenden Entscheidungskriterien erfinden.
- Keine BPMN erzeugen, wenn die Aufnahme nur auf Freitext basiert.
- Keine Rollen aus Aktivitätsnamen ableiten, wenn sie nicht belegt sind.
- Keine Ausnahmefälle ignorieren, nur weil sie selten auftreten.
- Keine Optik-XML oder BPMN-Zeichnung als Quelle für neue fachliche Inhalte verwenden.
- Keine bestehenden Prozessinhalte überschreiben, ohne die Änderung zu begründen.
