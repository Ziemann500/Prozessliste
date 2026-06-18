---
id: EK-019
abteilung: Einkauf
ebene: L3
cluster: EOL & Abkündigung
prozessname: Einkaufsseitige EOL-Erkennung und Meldung
status: beschrieben
vollstaendigkeit_pct: 90
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-06-08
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
- Input 4: PCN-Meldungen, die von Lieferanten an den Einkauf gesendet werden
- Input 3: EOL-/LTB-Information aus externer EOL-Software; Software-Name noch unbekannt
- Input 1: Navision-Routine-Ergebnis (Artikelliste ohne einkaufbare Herstellerbezeichnung)
- Input 2: Hersteller-Lieferantenmatrix (EK-014) als Datenbasis

## Output
- Output 5: Kurzfristige EOL-Faelle sofort eskaliert
- Output 4: Neu hinzugekommene EOL-Teile mindestens monatlich an Entwicklung zur Entscheidung uebergeben
- Output 3: LTB-Datum und Datum der letzten moeglichen Lieferung am Herstellerartikel gepflegt
- Output 1: Meldung an Entwicklung mit betroffenen Artikeln
- Output 2: Anfrage an Entwicklung: Redesign, Alternativartikel oder LTB?

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Entwicklung (Empfänger der Meldung)

## Systeme und Daten
- Ergaenzung 2026-06-08: Der zustaendige Mitarbeiter erhaelt neben der Software auch alle PCN, die von Lieferanten an den Einkauf gesendet werden
- Ergaenzung 2026-06-08: Externe EOL-Software, Name unbekannt; bedient durch den fuer die Anlage neuer Artikel zustaendigen Mitarbeiter
- Ergaenzung 2026-06-08: Gepflegte Felder am Herstellerartikel: LTB-Datum und Datum der letzten moeglichen Lieferung
- Systeme / Masken / Listen: Navision (Routine), E-Mail
- Wichtige Datenobjekte / Felder: Herstellerbezeichnung, Einkaufssperren, EOL-Status

## Wesentliche Schritte
00. Neben der EOL-Software erhaelt der zustaendige Mitarbeiter alle PCN, die von Lieferanten an den Einkauf gesendet werden.
00. Wenn ein EOL-Datum sehr kurzfristig ist, eskaliert dieser Mitarbeiter sofort.
00. Dann wird sehr kurzfristig entschieden.
00. Einkauf ruft regelmaessig mindestens monatlich die neu hinzugekommenen EOL-Teile auf.
00. Diese Teile werden der Entwicklung zur Entscheidung ueber LTB-Menge oder Redesign gegeben.
0. Der fuer die Anlage neuer Artikel zustaendige Mitarbeiter bedient die EOL-Software und pflegt fuer Herstellerartikel LTB-Datum sowie Datum der letzten moeglichen Lieferung.
1. Navision-Routine läuft und identifiziert Artikel ohne einkaufbare Herstellerbezeichnung
2. Einkäufer prüft und meldet die betroffenen Artikel an Entwicklung
3. Einkauf fragt, welche Handlungsoption (Redesign / Alternativartikel / LTB) gewählt wird
4. Entwicklung antwortet und EK-026 wird ausgelöst

## Entscheidungen und Regeln
- Prozessregel: Bei sehr kurzfristigem EOL-Datum eskaliert der zustaendige Mitarbeiter sofort.
- Prozessregel: Einkauf prueft mindestens monatlich neu hinzugekommene EOL-Teile.
- Prozessregel: LTB-Datum und Datum der letzten moeglichen Lieferung werden am Herstellerartikel gepflegt.
- Entscheidung liegt bei Entwicklung: welche Option wird gewählt?
- Einkauf hat hier nur Meldepflicht, keine eigene Entscheidungskompetenz

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: EOL-Datum so kurzfristig, dass Eilentscheidung notwendig
- Paralleler Kanal: Entwicklung erhält EOL-Meldungen auch über eigene EOL-Software und PCN-Durchsicht — Einkauf-Meldung ist ergänzender Kanal

## Offene Fragen
- Geklaert 2026-06-08: Bei sehr kurzfristigem EOL-Datum eskaliert der Mitarbeiter, der das EOL-Datum eintraegt, sofort; dann wird sehr kurzfristig entschieden.
- Geklaert 2026-06-08: Neben der EOL-Software erhaelt diese Person alle PCN, die von Lieferanten an den Einkauf gesendet werden.
- Geklaert 2026-06-08: Einkauf ruft regelmaessig mindestens monatlich die neu hinzugekommenen EOL-Teile auf.
- Geklaert 2026-06-08: Name der EOL-Software ist nicht bekannt; der fuer die Anlage neuer Artikel zustaendige Mitarbeiter bedient sie und traegt fuer Herstellerartikel LTB-Datum sowie Datum der letzten moeglichen Lieferung ein.
- Wie oft läuft die Navision-Routine (täglich, wöchentlich)?
- Gibt es eine feste Eskalationsregel bei Kurzfristigkeit?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Trigger, Input, Output und Rollen klar; Routine-Frequenz offen
