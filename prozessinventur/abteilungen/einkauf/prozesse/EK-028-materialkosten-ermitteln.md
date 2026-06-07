---
id: EK-028
abteilung: Einkauf
ebene: L3
cluster: Stammdaten & Konditionen
prozessname: Materialkosten für neue Geräte ermitteln
status: beschrieben
vollstaendigkeit_pct: 75
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Materialkosten für neue Geräte ermitteln

## Kurzbild
- Zweck / Ergebnis: Für neue Geräte in der Entwicklung werden alle Materialkosten ermittelt und als Kalkulationsgrundlage an die Entwicklung zurückgemeldet
- In Scope: Lieferantenzuordnung über Routine, Anfragen an Lieferanten, Preissammlung, Kalkulationsliste
- Out of Scope: Eigentliche Beschaffung, Freigabe des Geräts, NPI-Entscheidung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten & Konditionen
- E2E-Kontext: NPI (New Product Introduction)
- Vorprozess(e): Anfrage durch Entwicklung (informell)
- Folgeprozess(e): Kalkulation / Entscheidung in Entwicklung, ggf. EK-013 (Herstellerartikel anlegen)
- Trigger: Entwicklung bittet Einkauf um Materialkosten für ein neues Gerät

## Input
- Input 1: Teileliste / Stückliste des neuen Geräts (von Entwicklung)
- Input 2: Hersteller-Lieferantenmatrix (EK-014) zur automatischen Lieferantenzuordnung

## Output
- Output 1: Kalkulationsliste in Excel mit Materialkosten je Position
- Output 2: Liste geht per Mail an Entwicklung

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Entwicklung (Auftraggeber und Empfänger)

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Routine für Lieferantenzuordnung und Anfragenversand), Excel (Kalkulationsliste)
- Wichtige Datenobjekte / Felder: Herstellerbezeichnung, Lieferant, Angebotspreise, Kalkulationsliste

## Wesentliche Schritte
1. Stückliste des neuen Geräts ist in Navision angelegt (durch Entwicklung)
2. Navision-Routine liest Hersteller-Lieferantenmatrix und trägt Lieferanten zu neuen Teilen automatisch ein
3. Anfragen werden automatisch an Lieferanten versendet
4. Angebotspreise gehen ein und werden gesammelt
5. Fehlende Preise werden manuell nachgetragen
6. Kalkulationsliste wird in Excel befüllt und an Entwicklung gesendet

## Entscheidungen und Regeln
- Fehlende Preise werden manuell recherchiert oder geschätzt (kein festes Regelwerk bekannt)
- Routine läuft automatisch auf Basis Hersteller-Lieferantenmatrix

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Neue Teile ohne Herstellerbezeichnung → kein Lieferant automatisch eingetragen, manuelle Recherche nötig
- Ausnahme: Lieferant bekannt, aber kein aktueller Preis → Schätzwert oder Rückfrage

## Offene Fragen
- Schätzwerte werden nicht markiert → Empfänger weiß nicht, was belastbar ist (Qualitätsrisiko)
- Deadlines: werden ASAP bearbeitet; falls Deadline besteht, wird sie kommuniziert oder nachgefragt

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf vollständig beschrieben; Details zur Übergabe und Fristen offen
