---
id: MW-004
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Automatische Reservierungen tagsueber durchfuehren
status: beschrieben
vollstaendigkeit_pct: 72
owner_rolle: System / Materialwirtschaft
letzte_aktualisierung: 2026-06-15
---

# Automatische Reservierungen tagsueber durchfuehren

## Kurzbild
- Zweck / Ergebnis: Das System fuehrt im Laufe des Tages automatische Reservierungen bzw. Reservierungsaktualisierungen durch.
- In Scope: Automatische Reservierung waehrend des Tages, Anwendung der Reservierungsregeln, Dokumentation der Regelstelle.
- Out of Scope: Naechtliche Reservierungslaeufe (siehe MW-003), manuelle Reservierungen und Korrekturen (siehe MW-002), Detailausformulierung der Reservierungsregeln.

## Einordnung
- Abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Order2Delivery, Make2Stock, ETO
- Vorprozess(e): Geaenderte oder neue Bedarfe, Bestaende, Bestellungen, Fertigungsauftraege, Verkaufsauftraege oder Reservierungen im Tagesverlauf; ggf. Massnahmen aus EK-010/EK-012 mit Reservierungswirkung
- Folgeprozess(e): MW-002 Reservierungen manuell verwalten und anlegen bei Korrekturbedarf, MW-003 Naechtliche Reservierungslaeufe durchfuehren, Lieferung, Fertigungsauftrag-Ausfuehrung
- Trigger: Systemische Aenderung im Laufe des Tages, die eine automatische Reservierung oder Reservierungsaktualisierung ausloest

## Input
- Input 1: Bereits angelegte Reservierungen
- Input 2: Verkaufsauftraege
- Input 3: Fertigungsauftraege
- Input 4: Bestellungen
- Input 5: Lagerbestaende
- Input 6: Tagesaktuelle Aenderungen an diesen Daten
- Input 7: Tagesaktuelle Massnahmen aus EK-010/EK-012, die Reservierungen unmittelbar beeinflussen

## Output
- Output 1: Automatisch neu angelegte oder geaenderte Reservierungen im Tagesverlauf
- Output 2: Aktualisierte Reservierungssicht in Navision
- Output 3: Grundlage fuer manuelle Korrektur in MW-002, falls die automatische Reservierung fachlich nicht passt

## Rollen
- Hauptrolle / Owner: System / Materialwirtschaft
- Beteiligte Rollen: Materialwirtschaft / Einkauf, Produktion, Vertrieb, Projektierung, ERP-Verantwortlicher bei technischer Stoerung
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision, Reservierungslogik
- Wichtige Datenobjekte / Felder: Reservierung, Verkaufsauftrag, Fertigungsauftrag, Bestellung, Lagerbestand, Reservierungsregel
- Relevante Stammdaten / Belege: Artikel, Verkaufsauftrag, Fertigungsauftrag, Bestellung, Lagerbestand, bestehende Reservierungen

## Wesentliche Schritte
1. Im Laufe des Tages aendern sich relevante Daten, z. B. Auftraege, Bestaende, Bestellungen oder bestehende Reservierungen.
2. Das System erkennt den Reservierungsbedarf bzw. Aktualisierungsbedarf.
3. Das System fuehrt die automatische Reservierung anhand der Reservierungsregeln durch.
4. Reservierungen werden neu angelegt oder geaendert.
5. Die aktualisierte Reservierungssicht steht in Navision zur Verfuegung.
6. Bei fachlich falschen oder veralteten Reservierungen greift MW-002 bei Korrekturbedarf manuell ein.

## Entscheidungen und Regeln
- Regel / Logik: Die automatische Reservierung im Tagesverlauf erfolgt anhand der Reservierungsregeln.
- Regel / Logik: Detailregeln werden nicht in dieser Prozessbeschreibung ausformuliert, sondern spaeter in der Regeldokumentation erfasst.
- Regel / Logik: Wenn automatische Reservierungen fachlich nicht passen, erfolgt die manuelle Korrektur ueber MW-002.
- Regel / Logik: EK-010/EK-012-Massnahmen haben unmittelbaren Einfluss auf Reservierungen. Die Reservierungswirkung wird als Kombination aus MW-002, MW-003 und MW-004 abgebildet; MW-004 verarbeitet den automatischen Tagesanteil.
- Regel / Logik: Storno fuehrt sofort automatisch dazu, dass Reservierungen geloescht werden. Verschieben von Fertigungsauftrag oder Verkaufsauftrag fuehrt nicht direkt zur Reservierungsloeschung, sondern erzwingt vorher Storno.
- Regel / Logik: Der Versuch einer Verschiebung fuehrt zu einer Systemmeldung, dass Reservierungsposten vorhanden sind. Diese Meldung unterbricht bzw. verhindert die Verschiebung, bis vorher storniert wurde.
- Regel / Logik: Den Storno nach der Reservierungsposten-Meldung fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will. Sonst kann sie die Aktion nicht fortsetzen.
- Regel / Logik: Dabei wird kein Beleg storniert, sondern der Reservierungsposten.
- Manuelle Ermessensentscheidungen: keine im automatischen Lauf selbst.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Neue automatische Reservierung im Tagesverlauf.
- Variante: Geaenderte automatische Reservierung im Tagesverlauf.
- Ausnahme: Automatische Reservierung passt fachlich nicht -> manuelle Korrektur in MW-002.
- Fehlerfall: Technische Stoerung der automatischen Reservierungslogik -> Klaerung mit ERP-Verantwortlichem.
- Medienbruch / Nebenliste: keine bekannt.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch?: noch offen
- Was war besonders?: noch offen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: keine eigene Kennzahl dokumentiert
- Fristen / SLA / Zielwerte: keine eigene Frist dokumentiert
- Prozessfrequenz: laufend / anlassbezogen im Tagesverlauf

## Risiken, Probleme, Hinweise
- ERP-kritisch: Automatische Reservierungen im Tagesverlauf muessen dieselben fachlich freigegebenen Reservierungsregeln verwenden wie die uebrigen Reservierungsprozesse.
- ERP-kritisch: Neue und geaenderte Reservierungen muessen nachvollziehbar sein, damit manuelle Korrekturen gezielt erfolgen koennen.
- ERP-kritisch: Wenn Massnahmen aus EK-010/EK-012 tagsueber Reservierungen beeinflussen, muss diese Rueckwirkung nachvollziehbar und ggf. korrigierbar sein.
- Hinweis: Detailregeln gehoeren spaeter in die Regeldokumentation.

## Offene Fragen
- Frage 1 (geklaert 2026-06-13): Es gibt automatische Reservierungen im Laufe des Tages als eigenen Materialwirtschaftsprozess.
- Frage 2 (geklaert 2026-06-13): Die automatische Reservierung erfolgt anhand der Reservierungsregeln.
- Frage 3 (offen): Welche Systemereignisse loesen tagsueber eine automatische Reservierung oder Aenderung aus?
- Frage 4 (offen): Werden automatische Tagesreservierungen irgendwo protokolliert oder nur als aktualisierte Reservierung sichtbar?
- Frage 5 (geklaert 2026-06-15): Storno fuehrt sofort automatisch zum Loeschen der betroffenen Reservierungen. Verschieben von Fertigungsauftrag oder Verkaufsauftrag erzwingt vorher Storno.
- Frage 6 (geklaert 2026-06-15): Bei Fertigungsauftrags- oder Verkaufsauftragsverschiebung wird kein Beleg storniert, sondern der Reservierungsposten.
- Frage 7 (geklaert 2026-06-15): Den Storno nach der Meldung ueber Reservierungsposten fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will.
- Frage 8 (geklaert 2026-06-15): Storno-Objekt ist der Reservierungsposten, kein Beleg.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-13
- Statusbegruendung: Eigener Tagesprozess, automatische Reservierung, Regelverweis und Abgrenzung zu MW-002/MW-003 sind beschrieben; konkrete Trigger und Protokollierung bleiben offen.
- Naechster Vertiefungsschritt: Ausloesende Systemereignisse und Sichtbarkeit/Protokollierung klaeren.
