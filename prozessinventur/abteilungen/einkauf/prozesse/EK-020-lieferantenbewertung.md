---
id: EK-020
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Lieferantenbewertung durchführen
status: kandidat
vollstaendigkeit_pct: 74
owner_rolle: Einkauf
letzte_aktualisierung: 2026-06-09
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
- Systeme / Masken / Listen: Excel (Bewertungsdatei), Navision (Datenbasis), Lieferantenuebersicht mit Jahresumsaetzen
- Wichtige Datenobjekte / Felder: Liefertreue, Reklamationsanzahl, Kulanz, Gesamtbewertung, Jahresumsatz je Lieferant

## Wesentliche Schritte
1. Kennzahlen aus Navision ermitteln
2. Manuelle Kriterien eintragen
3. Gesamtbewertung je Lieferant erstellen

## Laufende Beobachtung Top-10-Lieferanten
- Die 10 groessten Lieferanten werden staendig beobachtet.
- Grundlage fuer die Bestimmung ist eine Lieferantenuebersicht, in der die Umsaetze des Jahres sichtbar sind. Diese Uebersicht kann jederzeit aufgerufen werden.
- Beobachtet werden insbesondere Konditionen, Lieferverhalten und Auffaelligkeiten.
- Diese Beobachtung ist operative Lieferantensteuerung und ergaenzt die jaehrliche Lieferantenbewertung.
- Die Umsatzuebersicht selbst ist jederzeit verfuegbar. Konkrete Beobachtungen, Verhandlungen oder Massnahmen zu Top-10-Lieferanten werden nicht separat dokumentiert.
- Konsequenz: Wenn das Einkaufsvolumen bei einem Lieferanten sinkt, fuehren die Einkaeufer Gespraeche mit dem Lieferanten (Schnittstelle zu EK-018).
- Ziel dieser Gespraeche: Ursachenanalyse fuer das sinkende Einkaufsvolumen und Motivation des Lieferanten hochhalten.
- Konsequenz schlechte Bewertung: Eine Lieferantensperre kann letztlich Konsequenz einer schlechten Lieferantenbewertung sein (Umsetzung ueber Kreditorenkarte, siehe EK-022).

## Offene Fragen
- Frage 1: Wer führt die Bewertung durch?
- Frage 2: Was passiert mit dem Ergebnis — wird es mit dem Lieferanten besprochen, intern dokumentiert, oder hat es Konsequenzen für die Matrix?
- Frage 3: Welche Kriterien werden automatisch gemessen und welche manuell?
- Frage 4: Gibt es eine Mindestbewertung, bei der Konsequenzen folgen?
- Frage 5 (teilweise geklaert 2026-06-09): Die 10 groessten Lieferanten werden staendig beobachtet.
- Frage 6 (geklaert 2026-06-09): Die 10 groessten Lieferanten werden ueber eine jederzeit aufrufbare Lieferantenuebersicht mit Jahresumsaetzen bestimmt.
- Frage 7 (geklaert 2026-06-09): Konkrete Beobachtungen, Verhandlungen oder Massnahmen zu Top-10-Lieferanten werden nicht separat dokumentiert.
- Frage 8 (geklaert 2026-06-09): Wenn das Einkaufsvolumen sinkt, werden Gespraeche mit dem Lieferanten gefuehrt.
- Frage 9 (teilweise geklaert 2026-06-09): Die Einkaeufer fuehren diese Gespraeche.
- Frage 10 (geklaert 2026-06-09): Ziele sind Ursachenanalyse und die Motivation des Lieferanten hochzuhalten.
- Frage 11 (teilweise geklaert 2026-06-09): Eine Lieferantensperre kann Konsequenz einer schlechten Lieferantenbewertung sein.

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Prozess bekannt, Kriterien und Konsequenzen noch offen
- Nächster Vertiefungsschritt: Kriterien, Konsequenzen und Zuständigkeit klären
