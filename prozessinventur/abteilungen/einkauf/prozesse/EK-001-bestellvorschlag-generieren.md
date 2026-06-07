---
id: EK-001
abteilung: Einkauf
ebene: L3
cluster: Bedarf und Entstehung im Bestellvorschlag
prozessname: Bestellvorschlag generieren
status: kandidat
vollstaendigkeit_pct: 50
owner_rolle: System (automatisch)
letzte_aktualisierung: 2026-05-08
---

# Bestellvorschlag generieren

## Kurzbild
- Zweck / Ergebnis: Tägliche Delta-Ansicht offener Beschaffungsbedarfe als Arbeitsgrundlage für den Einkauf
- In Scope: Automatischer Lauf, Ausgabe der neuen Bedarfe je Zeitraster
- Out of Scope: Bewertung, Mengenentscheidung, Auslösung der Bestellung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bedarf und Entstehung im Bestellvorschlag
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): Bedarfserzeugung (Stückliste, Fertigungsauftrag, Mindestbestand)
- Folgeprozess(e): EK-002 Bedarfe verteilen, EK-003 Einkaufsmenge festlegen
- Trigger: Nächtlicher automatischer Lauf (custom-Programm in Navision)

## Input
- Input 1: Bedarfe aus Fertigungsaufträgen, Stücklisten, Mindestbeständen
- Input 2: Lagerbestand und offene Bestellmengen

## Output
- Output 1: Bestellvorschlagsliste in Navision (nur neue/geänderte Bedarfe = Delta-Ansicht)
- Output 2: Zeitliche Einordnung je Position: sofort / 1M / 2M / 3M / 4M / 5M / 6M / allzeit

## Rollen
- Hauptrolle / Owner: System (nächtlicher Lauf)
- Beteiligte Rollen: Einkaufsleiter (Sichtung), Einkäufer (Bearbeitung)
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellvorschlag (custom)
- Wichtige Datenobjekte / Felder: Bedarf, Zeitraster-Spalten, Mengenspalte (voreingestellt auf 6M-Bedarf)
- Relevante Stammdaten: Artikel, Stücklisten, Fertigungsaufträge, Mindestbestandsregeln

## Wesentliche Schritte
1. Nächtlicher Lauf startet automatisch
2. System ermittelt Deltas (neue oder veränderte Bedarfe seit letztem Lauf)
3. Bedarfe werden mit Zeitraster-Spalten ausgegeben
4. Mengenspalte wird auf 6M-Bedarf vorbelegt

## Entscheidungen und Regeln
- Regel / Logik: Nur neue Bedarfe werden angezeigt (Delta-Ansicht, keine Wiederholung bekannter Positionen)
- Manuelle Ermessensentscheidungen: keine in diesem Schritt

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Bestandsabweichungen können nachträglich neue Positionen erzeugen (→ dann Eilbedarf)
- Medienbruch / Nebenliste: keine bekannt

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd
- Kurzablauf: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: täglich (nächtlicher Lauf)

## Risiken, Probleme, Hinweise
- Vermutete Lücken in der Beschreibung: Welche Bedarfsarten fließen genau ein? Werden Projektbedarfe separat behandelt?

## Offene Fragen
- Frage 1: Welche Bedarfsarten fließen in den Bestellvorschlag ein — nur Fertigungsaufträge und Mindestbestände, oder auch Projektbedarfe?
- Frage 2: Was passiert, wenn der nächtliche Lauf fehlschlägt?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-07
- Statusbegründung: Grundstruktur bekannt, Detailfelder noch offen
- Nächster Vertiefungsschritt: Bedarfsarten klären
