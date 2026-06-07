---
id: EK-011
abteilung: Einkauf
ebene: L3
cluster: Anfragewesen / RFQ
prozessname: Angebots-Anmahnungen versenden
status: beschrieben
vollstaendigkeit_pct: 60
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-08
---

# Angebots-Anmahnungen versenden

## Kurzbild
- Zweck / Ergebnis: Fehlende Angebote werden erneut angefragt, damit die Bestellung nicht blockiert wird
- In Scope: Erkennen fehlender Angebote, Wiederauslösung der Anfrage
- Out of Scope: Erstversand der Anfragen (→ EK-004)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Anfragewesen / RFQ
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-004 Anfragen erstellen und versenden
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswählen
- Trigger: Einkäufer kann nicht bestellen, weil Angebote für eine Position fehlen

## Input
- Input 1: Position im Bestellvorschlag mit fehlendem Angebot
- Input 2: Datum der Bedarfsentstehung als zeitlicher Kontext

## Output
- Output 1: Erneut versendete Anfrage an Lieferanten

## Rollen
- Hauptrolle / Owner: Einkäufer (auch: Kollegin 3 lt. Aufgabenzuordnung — Abgrenzung tbd)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Anfragemaske, "gesendet"-Haken
- Wichtige Datenobjekte / Felder: Haken "gesendet" auf dem Angebotsdokument, Datum der Bedarfsentstehung

## Wesentliche Schritte
1. Einkäufer stellt fest: Angebot fehlt, Bestellung nicht möglich
2. "gesendet"-Haken im Navision-Angebot wird entfernt
3. Anfrage-Routine (wie EK-004) versendet die Anfrage erneut per Mail
4. Bei kritischem Bedarf: zusätzlich Telefonat mit Lieferanten

## Entscheidungen und Regeln
- Manuelle Ermessensentscheidungen: Wann ist ein Telefonat notwendig? (Dringlichkeit, Datum Bedarfsentstehung)
- Kein eigener automatischer Rhythmus — wird situativ ausgelöst

## Varianten, Ausnahmen und Fehlerfälle
- Eskalation: Telefonat bei kritischem Termin
- Ausnahme: Lieferant antwortet dauerhaft nicht → tbd (Lieferant abklemmen?)

## Offene Fragen
- Frage 1: Ist die Zuständigkeit für Angebots-Anmahnungen der Einkäufer selbst oder Kollegin 3?
- Frage 2: Gibt es eine Grenze, ab der ein Lieferant für künftige Anfragen gesperrt wird?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Mechanismus klar, Zuständigkeit und Eskalationsende offen
- Nächster Vertiefungsschritt: Zuständigkeit Einkäufer vs. Kollegin 3 klären
