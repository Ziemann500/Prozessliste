---
name: e2e-schnittstellen-pruefer
description: Prüft End-to-End-Schnittstellen, Rollenübergaben, externe Partner, Nachrichtenflüsse und Datenübergaben zwischen Prozessen, Abteilungen, Kunden, Lieferanten, Systemintegratoren, Produktion, Lager und ERP-/DMS-Systemen.
argument-hint: "<Prozess-ID, Abteilung oder Prozesskette>"
arguments:
  - scope
---

# Skill: E2E-Schnittstellen-Prüfer

## Zweck

Dieser Skill stellt sicher, dass ein Prozess nicht isoliert sauber aussieht, aber an seinen Übergaben unklar bleibt.

Er prüft, ob Vorprozesse, Folgeprozesse, Rollenwechsel, externe Partner, Nachrichtenflüsse, Datenobjekte und Übergabekriterien so beschrieben sind, dass BPMN-Collaboration, ERP-Anforderungen und spätere Sollprozesse daraus belastbar abgeleitet werden können.

## Warum dieser Skill wichtig ist

In diesem Projekt entstehen viele Fehler nicht im Einzelschritt, sondern an Übergaben:

- Vertrieb übergibt Kundendaten an Projektierung oder Einkauf
- Einkauf beschafft für Produktion, SMD-Fertigung, Projekt oder Refit
- Lager reserviert, entnimmt, bucht, sperrt oder stellt Material bereit
- Produktion benötigt Seriennummern, Chargen, Stücklisten und Dokumente
- Lieferanten senden Angebote, Auftragsbestätigungen, Teillieferungen oder Reklamationsantworten
- Systemintegratoren sollen künftig mehr Projekte durchführen
- Aftersales- und Refit-Aufträge benötigen andere Priorisierungen als Standardgeräte

Wenn diese Übergaben nicht sauber erfasst sind, entstehen in BPMN und ERP später Scheingenauigkeit, Medienbrüche und falsche Prozessgrenzen.

## Wann dieser Skill anzuwenden ist

Der Skill ist verpflichtend anzuwenden:

- wenn ein Prozess einen Vor- oder Folgeprozess hat
- wenn mehrere Abteilungen beteiligt sind
- wenn externe Partner beteiligt sind: Kunde, Lieferant, Systemintegrator, Spedition, Dienstleister
- wenn Nachrichtenflüsse in BPMN modelliert werden sollen
- wenn Daten vom Kunden benötigt werden
- wenn Reservierungen, Chargen, Seriennummern, DMS-Dokumente, Projektbezüge oder Kostenstellen übergeben werden
- wenn ein Prozess als E2E-Kette betrachtet wird
- vor der finalen Bewertung einer Abteilung als `abgeschlossen`
- vor ERP-Fit-Gap-Bewertungen mit prozessübergreifender Wirkung

## Eingaben

Prüfe mindestens:

1. die betroffene Prozessdatei oder Prozessdefinition
2. den Abteilungsindex
3. referenzierte Vor- und Folgeprozesse
4. zugehörige Regeldateien
5. `prozessinventur/referenz/prozessebenen.md`
6. `prozessinventur/referenz/ziel_und_pruefung.md`
7. `prozessinventur/referenz/glossar.md`
8. bei vorhandener BPMN: Pools, Lanes, Nachrichtenflüsse und Datenobjekte

## Prüflogik

### 1. Prozessgrenzen prüfen

Für jeden betrachteten Prozess muss klar sein:

- Wo beginnt der Prozess fachlich?
- Was ist der auslösende Trigger?
- Was gehört bewusst nicht mehr dazu?
- Wo endet der Prozess fachlich?
- Welcher Folgeprozess übernimmt?
- Welches Ergebnis oder Objekt wird übergeben?

Ein Prozess darf nicht nur deshalb verlängert werden, weil dieselbe Person danach noch etwas anderes macht.

### 2. Übergaben identifizieren

Ermittle alle Handoffs:

| Übergabe-ID | Von | An | Objekt/Nachricht | Auslöser | Übergabekriterium | Folgeprozess | Status |
|---|---|---|---|---|---|---|

Typische Übergaben:

- Kunde → Vertrieb/Projektierung: Anfrage, Kundendaten, technische Anforderungen
- Vertrieb/Projektierung → Einkauf: Bedarf, Projektbezug, Liefertermin, Priorität
- Einkauf → Lieferant: Anfrage, Bestellung, Reklamation, Terminwunsch
- Lieferant → Einkauf: Angebot, Auftragsbestätigung, Liefertermin, Ersatzvorschlag
- Einkauf → Lager: erwarteter Wareneingang, Sperrhinweis, Teillieferung, Sonderbeschaffung
- Lager → Produktion/SMD: reserviertes oder bereitgestelltes Material
- Produktion/SMD → Lager/ERP: Verbrauch, Seriennummern, Ausschuss, Rückmeldung
- Service/Aftersales → Einkauf/Lager: Ersatzteilbedarf, Refit-Bedarf, Seriennummer, Gerätedaten
- Prozess → DMS: Dokument, Nachweis, Zeichnung, Freigabe, Prüfprotokoll

### 3. Datenübergaben prüfen

Jede Übergabe braucht:

- Datenobjekt oder Nachricht
- Sender
- Empfänger
- Zeitpunkt oder Ereignis
- Pflichtdaten
- Qualitätskriterium
- Ablageort oder System
- Umgang mit fehlenden/falschen Daten

Besonders kritisch in diesem Projekt:

- Artikelnummer
- Herstellerartikelnummer
- Lieferant
- Kunde
- Projekt/Auftrag
- Gerätetyp
- Seriennummer
- Chargennummer
- DMS-Dokumentreferenz
- Stückliste
- Reservierung
- Liefertermin
- Kostenstelle/Kostenträger
- Aftersales-/Refit-Bezug
- Systemintegrator-Bezug

### 4. Rollen und Verantwortlichkeiten prüfen

Für jede Übergabe muss klar sein:

- Wer erzeugt die Information?
- Wer prüft die Information?
- Wer darf korrigieren?
- Wer trägt die Verantwortung bei fehlenden Daten?
- Wer eskaliert?
- Wer ist fachlicher Owner?

Wenn `Einkauf`, `Lager`, `Vertrieb`, `Produktion`, `Projektleitung`, `SMD-Fertigung`, `QS`, `ERP-System` oder `DMS` unklar verwendet werden, muss die Rolle geschärft werden.

### 5. BPMN-Collaboration prüfen

Wenn externe Partner oder eigenständige Organisationseinheiten beteiligt sind:

- Externe Partner als Pool modellieren, nicht als interne Lane.
- Nachrichtenflüsse zwischen Pools verwenden.
- Interne Sequenzflüsse nicht über Poolgrenzen ziehen.
- Systeme nur dann als Lane verwenden, wenn das System tatsächlich Prozessakteur ist.
- Kunden-, Lieferanten- oder Systemintegratorantworten als Nachricht oder Ereignis modellieren, wenn sie den Ablauf steuern.

### 6. E2E-Risiken dokumentieren

Typische Risiken:

- Übergabeobjekt ist nicht definiert
- Folgeprozess ist unbekannt
- Datenqualität wird nicht geprüft
- Medienbruch über E-Mail oder Excel ist nicht sichtbar
- Verantwortlichkeit bei Fehlern ist unklar
- DMS-Ablage ist unklar
- ERP-Zielsystem braucht Feld/Status, der im Ist-Prozess nicht sauber vorhanden ist
- Systemintegrator soll künftig übernehmen, aber Übergabepaket ist nicht definiert

## Bewertungsmodell

Bewerte von 0 bis 10:

| Kriterium | Gewicht |
|---|---:|
| Prozessgrenzen und E2E-Kontext klar | 20 % |
| Übergaben vollständig identifiziert | 20 % |
| Datenobjekte und Nachrichten ausreichend beschrieben | 20 % |
| Rollen, Owner und Verantwortlichkeiten klar | 15 % |
| Fehlerfälle, Rückfragen und Eskalationen beschrieben | 15 % |
| BPMN-Collaboration-Regeln einhaltbar | 10 % |

Mindestscore für E2E-Freigabe: **9,0/10**.

## Ausgabeformat

```markdown
# E2E-Schnittstellenprüfung <Scope>

## Ergebnis
- Score: x,x/10
- Status: freigegeben | nacharbeiten | blockiert

## Übergabematrix
| ID | Von | An | Objekt/Nachricht | Pflichtdaten | Folgeprozess | Status |
|---|---|---|---|---|---|---|

## Blocker
| Fundstelle | Problem | Warum kritisch | Klärfrage |
|---|---|---|---|

## E2E-Risiken
| Risiko | Auswirkung auf BPMN/ERP | Empfehlung |
|---|---|---|

## Nächste beste Fragen
1. ...
2. ...
```

## Reparaturregeln

- Fehlende Übergaben nicht erfinden.
- Vermutete Folgeprozesse als `offen` oder `vermutet` markieren.
- Nur eindeutige Projektinformationen als bestätigte Übergabe dokumentieren.
- Bei klaren Strukturfehlern dürfen Links, Tabellen, IDs und Statusfelder ergänzt werden.
- Bei fachlicher Unsicherheit immer eine konkrete Interviewfrage erzeugen.

## Zusammenspiel mit anderen Skills

- Mit `prozessinventur` verwenden, wenn neue Prozesse oder Prozesskandidaten aus Übergaben entstehen.
- Mit `md-bpmn-faehigkeitspruefer` verwenden, wenn Handoffs für BPMN benötigt werden.
- Mit `erp-fit-gap-pruefer` verwenden, wenn Übergaben in ERP-Anforderungen übersetzt werden.
- Mit `artefakt-konsistenz-pruefer` verwenden, wenn Vor-/Folgeprozess-Verweise über mehrere Dateien synchronisiert werden.
