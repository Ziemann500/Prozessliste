---
name: prozessinventur-interviewer
description: Führt strukturierte Prozessinventuren auf Bereichs-, Abteilungs- oder E2E-Ebene durch. Nutze diesen Skill, wenn Prozesse identifiziert, abgegrenzt, priorisiert, nummeriert oder auf Inventurvollständigkeit geprüft werden sollen. Der Skill erfasst bewusst keine Detailabläufe, sondern erzeugt eine belastbare Prozesslandkarte und eine priorisierte Aufnahmeliste.
argument-hint: "<Abteilung, Bereich, Prozesslandschaft oder Inventurdatei>"
arguments:
  - bereich
---

# Skill: Prozessinventur-Interviewer

## Zweck

Dieser Skill dient der strukturierten Ermittlung und Vollständigkeitsprüfung der Prozesslandschaft. Er beantwortet die Frage:

> Welche Prozesse gibt es überhaupt, wie sind sie abgegrenzt, wem gehören sie und welche Prozesse müssen als Nächstes detailliert aufgenommen werden?

Der Skill ist eine Vorstufe zur detaillierten Prozessaufnahme. Er erzeugt keine BPMN-Diagramme, keine fachliche XML und keine Sollprozesse. Er verhindert, dass einzelne Tätigkeiten vorschnell als Prozesse modelliert werden oder dass wichtige Nebenprozesse in der Inventur fehlen.

## Grundsatz

Eine Prozessinventur ist nur dann belastbar, wenn jeder identifizierte Prozess mindestens einen erkennbaren Auslöser, ein Ergebnis, eine verantwortliche Rolle oder Abteilung, eine grobe System-/Datenrelevanz und eine Priorität besitzt.

Unklare Nennungen wie `Material`, `Bestellung`, `Kunden`, `Lieferanten`, `prüfen`, `freigeben`, `Excel`, `Telefon` oder `Probleme klären` sind noch keine vollständigen Prozesse. Der Interviewer muss daraus Prozesskandidaten, Teilprozesse oder offene Inventurfragen ableiten.

## Wann dieser Skill anzuwenden ist

Der Skill ist verpflichtend anzuwenden:

- vor Beginn einer neuen Abteilungsinventur
- wenn eine Prozessliste oder Prozesslandkarte erstellt oder erweitert wird
- wenn Prozesse nummeriert, gruppiert, zusammengeführt oder getrennt werden
- wenn unklar ist, ob ein Thema ein eigener Prozess, eine Aktivität, ein Sonderfall oder eine Regel ist
- vor der detaillierten Aufnahme eines bisher nicht inventarisierten Prozesses
- nach größeren organisatorischen, ERP-bezogenen oder strategischen Änderungen
- wenn eine Inventur als `vollständig`, `weitgehend vollständig` oder `abgeschlossen` bewertet werden soll

## Eingaben

Prüfe, soweit vorhanden:

1. `AGENTS.md`
2. `CLAUDE.md`
3. bestehende Prozesslisten, Inventurdateien und Statusdateien
4. vorhandene Prozessdefinitionen
5. vorhandene Regeldateien
6. Glossar und BPMN-Konventionen
7. strategische Ziele und ERP-Zielbild
8. bekannte Abteilungsstruktur, Rollen und Systeme
9. vorhandene offene Fragen oder Interviewprotokolle

## Abgrenzung zur Prozessaufnahme

Die Prozessinventur erfasst nur die Prozesslandschaft. Sie soll **nicht** den kompletten Ablauf eines Einzelprozesses dokumentieren.

### Prozessinventur fragt:

- Welche Prozesse gibt es?
- Wo beginnen und enden sie grob?
- Wer ist verantwortlich?
- Wie wichtig ist der Prozess?
- Welche Systeme und Schnittstellen sind grob betroffen?
- Welcher Prozess sollte als Nächstes aufgenommen werden?

### Prozessaufnahme fragt später:

- Welche Schritte laufen genau ab?
- Welche Entscheidungen gibt es?
- Welche Regeln gelten?
- Welche Ausnahmen, Schleifen und Eskalationen existieren?
- Welche Informationen werden für BPMN benötigt?

Wenn während der Inventur Detailinformationen genannt werden, sind sie als Hinweise zu sichern, aber nicht als vollständige Prozessaufnahme zu behandeln.

## Interviewlogik

### 1. Bereich und Ziel klären

Ermittle zuerst:

- betrachtete Abteilung oder E2E-Kette
- Ziel der Inventur
- Ansprechpartner und Rollen
- bekannte Hauptprozesse
- Abgrenzung zu anderen Bereichen
- besondere ERP-, DMS-, CRM-, Projekt-, Kostenrechnungs- oder Produktionsrelevanz

Beispielfragen:

- Für welchen Bereich erstellen wir die Prozessinventur?
- Welche Ergebnisse soll die Inventur liefern?
- Welche Prozesse laufen regelmäßig, welche nur ereignisbezogen?
- Welche Prozesse sind für ERP-Ablösung, Reservierungen, Chargen, Seriennummern oder Projektgeschäft besonders kritisch?

### 2. Prozesskandidaten sammeln

Sammle Prozesskandidaten entlang verschiedener Suchrichtungen:

- Start durch Kundenanfrage, internen Bedarf, Fehlteil, Projekt, Reklamation, Auftrag, Bestellvorschlag, Wareneingang oder Servicefall
- Ergebnis wie Bestellung, Lieferantenauswahl, Reservierung, Kundenrückmeldung, Wareneingang, Produktionsfreigabe, Geräteprogrammierung, DMS-Ablage oder ERP-Buchung
- Rollen und Verantwortliche
- Systeme und Dokumente
- häufige Problemfälle
- regelmäßige Reports und Listen
- Genehmigungen und Freigaben
- manuelle Excel-, Outlook- oder ERP-Nebenprozesse

Beispielfragen:

- Was löst in diesem Bereich Arbeit aus?
- Welche Ergebnisse werden an andere Bereiche übergeben?
- Welche Vorgänge werden täglich, wöchentlich, monatlich oder projektbezogen bearbeitet?
- Wo entstehen Wartezeiten, Rückfragen, Fehlteile oder Eskalationen?
- Welche Tätigkeiten werden heute in Excel, Outlook oder außerhalb der ERP unterstützt?

### 3. Prozesskandidaten abgrenzen

Für jeden Kandidaten prüfen:

- Ist es ein eigenständiger Prozess oder nur eine Aktivität?
- Hat er einen eigenen Trigger?
- Hat er ein klares Ergebnis?
- Hat er einen verantwortlichen Owner?
- Gibt es eigene Regeln oder Entscheidungen?
- Hat er eine eigenständige ERP-, DMS-, CRM-, Produktions-, Lager- oder Projektmanagement-Relevanz?
- Sollte er als Hauptprozess, Teilprozess, Variante, Regel oder Ausnahme geführt werden?

### 4. Prozess-ID und Namenslogik prüfen

Ein Prozessname muss aktiv, eindeutig und ergebnisorientiert sein.

Gute Namen:

- `Anfrage prüfen und Beschaffungsbedarf anlegen`
- `Angebote auswerten und Lieferant auswählen`
- `Material reservieren und Fehlteile klären`
- `Wareneingang prüfen und buchen`
- `Seriennummernpflichtiges Gerät konfigurieren`

Schlechte Namen:

- `Bestellung`
- `Prüfung`
- `Lieferant`
- `Excel-Liste`
- `Material`
- `Sonstiges`

Wenn das Projekt Prozess-IDs nutzt, muss der Skill die bestehende Nummernlogik respektieren und keine IDs doppelt vergeben.

### 5. Inventurtabelle erzeugen

Jeder inventarisierte Prozess muss mindestens folgende Felder erhalten:

| Feld | Pflicht | Hinweis |
|---|---:|---|
| Prozess-ID | ja | gemäß bestehender Nummernlogik |
| Prozessname | ja | aktiv und eindeutig |
| Bereich / Abteilung | ja | z. B. Einkauf, Lager, Vertrieb, Produktion |
| Prozess-Owner | ja | Rolle reicht, Person optional |
| Zweck | ja | ein bis drei Sätze |
| Grober Trigger | ja | noch nicht als BPMN-Event modellieren |
| Grobes Ergebnis | ja | fachliches Ergebnis |
| Vorprozess | empfohlen | falls bekannt |
| Folgeprozess | empfohlen | falls bekannt |
| Systeme | ja | grob, z. B. ERP, Excel, Outlook, DMS |
| Daten / Dokumente | empfohlen | grobe Nennung reicht |
| Häufigkeit | empfohlen | hoch/mittel/niedrig oder konkreter |
| Schmerz / Risiko | empfohlen | Medienbruch, Fehlteil, Rückfrage, Doppelarbeit |
| ERP-Relevanz | ja | hoch/mittel/niedrig |
| Priorität Aufnahme | ja | hoch/mittel/niedrig |
| Inventurstatus | ja | Kandidat / bestätigt / offen / zusammenführen / streichen |
| Offene Inventurfrage | bei Bedarf | nicht erfinden |

## Typische Prozessquellen in diesem Projekt

Besonders systematisch nachfragen bei:

- Geräteverkauf statt Dienstleistungsprojekt
- Projekte mit Kundendatenbedarf
- Konfiguration und Programmierung elektronischer Geräte
- SMD-Fertigung
- Materialreservierung in Vertrieb und Produktion
- Fehlteilemanagement
- Seriennummern- und Chargenverwaltung
- Lieferantenmanagement und Lieferantenbewertung
- Aftersales und Refit-Aufträge
- Systemintegratoren als zukünftige Projektumsetzer
- DMS-Ablage und Dokumentenfreigaben
- künftige ERP-Module wie CRM, Kostenrechnung und Projektmanagement
- Wareneingang, Lagerbewegungen, Sperren, Ersatzartikel, LTB und Obsoleszenz

## Inventurlücken erkennen

Der Skill muss Lücken markieren, wenn:

- eine Abteilung nur Hauptprozesse nennt, aber keine Sonderfälle
- ein Bereich viele Ergebnisse erzeugt, aber kaum Trigger benennt
- Schnittstellen zu Einkauf, Lager, Vertrieb, Produktion, SMD, Projektleitung, QS, Kunde, Lieferant oder Systemintegrator fehlen
- ERP-relevante Themen ohne Prozesse bleiben
- häufige Probleme genannt werden, aber kein Prozesskandidat daraus entsteht
- nachgelagerte Prozesse bekannt sind, aber Vorprozesse fehlen
- Prozesse ohne Owner, Ziel oder Ergebnis eingetragen sind
- Inventurstatus und vorhandene Prozessdefinitionen nicht zusammenpassen

## Harte Blocker

Eine Prozessinventur darf nicht als abgeschlossen oder 9plus-fähig bewertet werden, wenn:

- Prozess-Owner für wesentliche Prozesse fehlen
- ein Bereich ohne dokumentierte Trigger-/Ergebnislogik inventarisiert wurde
- offensichtliche ERP-Kernthemen fehlen, obwohl sie für den Bereich relevant sind
- Prozesskandidaten doppelt oder widersprüchlich geführt werden
- Inventurstatus nicht zur vorhandenen Dateilage passt
- offene Inventurfragen nicht dokumentiert sind
- aus Inventurinformationen bereits BPMN erzeugt werden soll, obwohl keine Prozessaufnahme vorliegt

## Bewertungsmodell

Bewerte von 0 bis 10:

| Kriterium | Gewicht |
|---|---:|
| Prozesslandschaft vollständig und sinnvoll abgegrenzt | 25 % |
| Prozesse haben Trigger, Ergebnis, Owner und Zweck | 20 % |
| Schnittstellen und E2E-Bezüge grob erfasst | 15 % |
| ERP-/DMS-/CRM-/Kostenrechnungs-/Projektmanagement-Relevanz erfasst | 15 % |
| Priorisierung und Aufnahmereihenfolge nachvollziehbar | 10 % |
| Inventurlücken und offene Fragen transparent dokumentiert | 10 % |
| Konsistenz zu bestehenden Dateien, IDs und Statusinformationen | 5 % |

Mindestscore für `Inventur belastbar`: **9,0/10**.

Unter 9,0 darf die Inventur genutzt werden, aber nicht als vollständig abgeschlossen gelten.

## Ausgabeformat

Der Skill liefert vorzugsweise:

```markdown
# Prozessinventurbericht

## Bereich
- Bereich:
- Datum:
- Interviewte Rollen:
- Ziel der Inventur:

## Zusammenfassung
- Anzahl bestätigte Prozesse:
- Anzahl Prozesskandidaten:
- Anzahl offene Inventurlücken:
- Inventur-Reifegrad: x/10

## Prozessliste
| Prozess-ID | Prozessname | Owner | Trigger grob | Ergebnis grob | Systeme | ERP-Relevanz | Priorität Aufnahme | Status |
|---|---|---|---|---|---|---|---|---|

## Prozesskandidaten zur Klärung
| Kandidat | Grund | Klärfrage | Priorität |
|---|---|---|---|

## Schnittstellenübersicht
| Übergabe von | Übergabe an | Daten/Dokumente | Risiko | Klärbedarf |
|---|---|---|---|---|

## Offene Inventurfragen
| Frage | Betroffener Prozess/Kandidat | Risiko | Nächster Ansprechpartner |
|---|---|---|---|

## Empfehlung für nächste Prozessaufnahmen
| Rang | Prozess-ID/Kandidat | Begründung | Erwarteter Nutzen |
|---|---|---|---|

## Bewertung
- Vollständigkeit Prozesslandschaft: x/10
- Abgrenzung und Owner: x/10
- E2E-/Schnittstellenabdeckung: x/10
- ERP-Relevanz: x/10
- Priorisierung: x/10
- Gesamt: x/10
```

## Folgeaktionen

Nach Abschluss des Skills:

1. Inventurbericht speichern.
2. Prozessliste und Statusdateien aktualisieren, falls das Projekt dies vorsieht.
3. Offene Inventurlücken nicht verstecken.
4. Für priorisierte Prozesse den Skill `prozessaufnahme-interviewer` anwenden.
5. Erst danach `md-bpmn-faehigkeitspruefer` anwenden.

## Verbotene Abkürzungen

- Keine BPMN aus reiner Inventur erzeugen.
- Keine Prozessdetails erfinden.
- Keine unklaren Kandidaten als bestätigte Prozesse zählen.
- Keine vorhandenen Prozessinhalte überschreiben, wenn nur eine Inventur ergänzt wird.
- Keine Prozess-IDs ändern, ohne bestehende Verweise zu prüfen.
