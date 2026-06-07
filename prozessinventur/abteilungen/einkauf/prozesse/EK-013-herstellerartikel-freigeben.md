---
id: EK-013
abteilung: Entwicklung
ebene: L3
cluster: NPI / Stammdaten
prozessname: Herstellerartikel anlegen und freigeben
status: kandidat
vollstaendigkeit_pct: 45
owner_rolle: Entwicklung (Anlage + Freigabe)
inventur_hinweis: KEIN Einkauf-Prozess — gehört zu Entwicklung. Aus Einkauf-Index entfernt (2026-05-10).
letzte_aktualisierung: 2026-05-10
---

# Herstellerartikel anlegen und freigeben

## Kurzbild
- Zweck / Ergebnis: Neue Herstellerartikel werden in Navision angelegt und für den Einkauf freigegeben
- In Scope: Anlage durch Entwicklung, Musterphase bei Fertigungsartikeln, Freigabe
- Out of Scope: Lieferantenzuordnung (→ EK-014), Bestellung selbst

## Einordnung
- Abteilung: Entwicklung (federführend), Einkauf (nachgelagert)
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: NPI, Procure2Stock
- Vorprozess(e): Entwicklungsentscheidung für neues Bauteil
- Folgeprozess(e): EK-014 Hersteller-Lieferantenmatrix pflegen
- Trigger: Neue Komponente oder neues Bauteil in der Entwicklung

## Input
- Input 1: Bauteilinformation aus der Entwicklung
- Input 2: Muster (bei Fertigungsartikeln)

## Output
- Output 1: Freigegebener Herstellerartikel in Navision
- Output 2: Basis für Lieferantenzuordnung in der Matrix

## Rollen
- Hauptrolle / Owner: Entwicklung
- Beteiligte Rollen: Einkauf (Musterbeschaffung bei Fertigungsartikeln)
- Externe Partner: Hersteller (Muster)

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Herstellerartikelstamm
- Wichtige Datenobjekte / Felder: Herstellerartikelnummer, Freigabestatus
- Relevante Stammdaten: Artikel, Hersteller

## Wesentliche Schritte
1. Entwicklung legt Herstellerartikel in Navision an
2. Bei Fertigungsartikel: Einkauf beschafft Muster
3. Entwicklung prüft Muster und gibt Herstellerartikel frei
4. Freigegebener Artikel steht für Bestellungen zur Verfügung

## Entscheidungen und Regeln
- Regel: Nur freigegebene Herstellerartikel dürfen bestellt werden
- Regel: Bei elektronischen Bauteilen nur Vertragsdistributoren (Ausnahme: Broker)
- Entscheidung: Freigabe liegt allein bei der Entwicklung

## Varianten, Ausnahmen und Fehlerfälle
- Variante: Elektronische Bauteile (kein Muster, direkt freigegeben)
- Variante: Fertigungsartikel (Muster erforderlich)
- Ausnahme Broker-Kauf (Elektronik): Nur wenn Vertragsdistributor nicht liefern kann (Verfügbarkeit)
  - Entwicklung muss Kauf vorab freigeben
  - Ware geht nach Wareneingang direkt zur Entwicklung (nicht ins Lager)
  - Entwicklung prüft und gibt frei → danach normale Einlagerung
  - Hinweis für Lager: eigener Wareneingangs-Pfad für Broker-Ware
- Hinweis: Für Fertigungslieferanten ist die Teilefreigabe durch Entwicklung gleichzeitig die implizite Lieferantenqualifikation (kein separater Qualifikationsprozess im Einkauf für diesen Typ → EK-022)

## Offene Fragen
- Frage 1: ~~Wer genehmigt den Kauf bei einem Broker?~~ → Entwicklung (geklärt)
- Frage 2: Wie ist der Freigabestatus in Navision technisch abgebildet?
- Frage 3: Wie wird die Entwicklungsprüfung beim Broker-Wareneingang in Navision abgebildet — gibt es einen Sperrbestand oder einen separaten Lagerort?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Grundstruktur bekannt, Details zu Freigabestatus und Ausnahmen offen
- Nächster Vertiefungsschritt: Broker-Ausnahme und Freigabestatus in Navision klären
