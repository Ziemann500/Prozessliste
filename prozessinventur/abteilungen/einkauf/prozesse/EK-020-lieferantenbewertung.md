---
id: EK-020
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Lieferantenbewertung durchführen
status: kandidat
vollstaendigkeit_pct: 40
owner_rolle: Einkauf
letzte_aktualisierung: 2026-05-08
---

# Lieferantenbewertung durchführen

## Kurzbild
- Zweck / Ergebnis: Jährliche strukturierte Bewertung der Lieferanten als Steuerungsgrundlage
- In Scope: Automatisch gemessene Kriterien + manuelle Bewertung
- Out of Scope: Lieferantenbesuche (→ EK-018), Reklamationsbearbeitung (→ EK-016)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock
- Vorprozess(e): EK-010 Lieferanmahnungen, EK-016 Reklamationen (liefern Datenbasis)
- Folgeprozess(e): ggf. Lieferantenentscheidung, Matrix-Anpassung (EK-014)
- Trigger: Jährlicher Rhythmus

## Input
- Input 1: Automatisch gemessene Kriterien aus Navision (z. B. Liefertreue, Anzahl Reklamationen)
- Input 2: Manuell eingetragene Kriterien (z. B. Kulanz, Flexibilität)

## Output
- Output 1: Lieferantenbewertung in Excel

## Rollen
- Hauptrolle / Owner: Einkauf (Einkaufsleiter oder Einkäufer — tbd)
- Beteiligte Rollen: tbd
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Excel (Bewertungsdatei), Navision (Datenbasis)
- Wichtige Datenobjekte / Felder: Liefertreue, Reklamationsanzahl, Kulanz, Gesamtbewertung

## Wesentliche Schritte
1. Kennzahlen aus Navision ermitteln
2. Manuelle Kriterien eintragen
3. Gesamtbewertung je Lieferant erstellen

## Offene Fragen
- Frage 1: Wer führt die Bewertung durch?
- Frage 2: Was passiert mit dem Ergebnis — wird es mit dem Lieferanten besprochen, intern dokumentiert, oder hat es Konsequenzen für die Matrix?
- Frage 3: Welche Kriterien werden automatisch gemessen und welche manuell?
- Frage 4: Gibt es eine Mindestbewertung, bei der Konsequenzen folgen?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Prozess bekannt, Kriterien und Konsequenzen noch offen
- Nächster Vertiefungsschritt: Kriterien, Konsequenzen und Zuständigkeit klären
