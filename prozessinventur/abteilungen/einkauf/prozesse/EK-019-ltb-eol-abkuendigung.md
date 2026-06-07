---
id: EK-019
abteilung: Einkauf
ebene: L3
cluster: EOL & Abkündigung
prozessname: Einkaufsseitige EOL-Erkennung und Meldung
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Einkaufsseitige EOL-Erkennung und Meldung

## Kurzbild
- Zweck / Ergebnis: Artikel ohne einkaufbare Herstellerbezeichnung werden erkannt und an Entwicklung gemeldet, damit rechtzeitig eine Entscheidung getroffen werden kann
- In Scope: Navision-Routine, Meldung an Entwicklung, Anfrage der Handlungsoption
- Out of Scope: Entscheidung über Redesign / Alternative / LTB (→ EK-026), LTB-Bestellung (→ EK-027)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: EOL & Abkündigung
- E2E-Kontext: LTB, ChangeMgmt
- Vorprozess(e): Hersteller-Lieferantenmatrix-Pflege (EK-014), EOL-Software in Entwicklung
- Folgeprozess(e): EK-026 LTB-Entscheidung koordinieren
- Trigger: Navision-Routine meldet Artikel, bei dem keine einkaufbare Herstellerbezeichnung mehr vorhanden ist

## Input
- Input 1: Navision-Routine-Ergebnis (Artikelliste ohne einkaufbare Herstellerbezeichnung)
- Input 2: Hersteller-Lieferantenmatrix (EK-014) als Datenbasis

## Output
- Output 1: Meldung an Entwicklung mit betroffenen Artikeln
- Output 2: Anfrage an Entwicklung: Redesign, Alternativartikel oder LTB?

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Entwicklung (Empfänger der Meldung)

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Routine), E-Mail
- Wichtige Datenobjekte / Felder: Herstellerbezeichnung, Einkaufssperren, EOL-Status

## Wesentliche Schritte
1. Navision-Routine läuft und identifiziert Artikel ohne einkaufbare Herstellerbezeichnung
2. Einkäufer prüft und meldet die betroffenen Artikel an Entwicklung
3. Einkauf fragt, welche Handlungsoption (Redesign / Alternativartikel / LTB) gewählt wird
4. Entwicklung antwortet und EK-026 wird ausgelöst

## Entscheidungen und Regeln
- Entscheidung liegt bei Entwicklung: welche Option wird gewählt?
- Einkauf hat hier nur Meldepflicht, keine eigene Entscheidungskompetenz

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: EOL-Datum so kurzfristig, dass Eilentscheidung notwendig
- Paralleler Kanal: Entwicklung erhält EOL-Meldungen auch über eigene EOL-Software und PCN-Durchsicht — Einkauf-Meldung ist ergänzender Kanal

## Offene Fragen
- Wie oft läuft die Navision-Routine (täglich, wöchentlich)?
- Gibt es eine feste Eskalationsregel bei Kurzfristigkeit?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Trigger, Input, Output und Rollen klar; Routine-Frequenz offen
