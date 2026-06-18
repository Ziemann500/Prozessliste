---
id: MW-003
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Naechtliche Reservierungslaeufe durchfuehren
status: beschrieben
vollstaendigkeit_pct: 84
owner_rolle: System / Materialwirtschaft
letzte_aktualisierung: 2026-06-15
---

# Naechtliche Reservierungslaeufe durchfuehren

## Kurzbild
- Zweck / Ergebnis: Das System verarbeitet nachts die bereits angelegten Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende und erzeugt daraus eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen.
- In Scope: Automatischer Reservierungslauf fuer Produktion, automatischer Reservierungslauf fuer Verkauf, Aktualisierung der Reservierungsliste, Laufkontrolle und Fehlerfall.
- Out of Scope: Manuelle Reservierungen, manuelle Korrekturen und Umbuchungen (siehe MW-002).

## Einordnung
- Abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Order2Delivery, Make2Stock, ETO
- Vorprozess(e): Bereits angelegte Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen, Lagerbestaende, ggf. Massnahmen aus EK-010/EK-012 mit Reservierungswirkung
- Folgeprozess(e): MW-002 Reservierungen manuell verwalten und anlegen bei Korrekturbedarf, Lieferung, Fertigungsauftrag-Ausfuehrung, EK-012 Fehlteileliste bei nicht ausreichendem Bestand
- Trigger: Naechtlicher automatischer Reservierungslauf in Navision

## Input
- Input 1: Bereits angelegte Reservierungen
- Input 2: Verkaufsauftraege
- Input 3: Fertigungsauftraege
- Input 4: Bestellungen
- Input 5: Lagerbestaende
- Input 6: Durch EK-010/EK-012 veraenderte Bestell-, Termin-, Auftrags- oder Reservierungslage, soweit sie im naechtlichen Lauf verarbeitet wird

## Output
- Output 1: Aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen
- Output 2: Aktualisierte Reservierungssicht fuer Produktion und Verkauf
- Output 3: Laufstatus im ERP-Fenster fuer erfolgreiche naechtliche Laeufe

## Rollen
- Hauptrolle / Owner: System / Materialwirtschaft
- Beteiligte Rollen: Einkaufsleiter, Leiter Projektierung, ERP-Verantwortlicher bei technischer Stoerung
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision, ERP-Fenster fuer erfolgreiche naechtliche Laeufe
- Wichtige Datenobjekte / Felder: Reservierung, Reservierungsliste, Laufstatus naechtlicher Reservierungslaeufe
- Relevante Stammdaten / Belege: Bestehende Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen, Lagerbestaende

## Wesentliche Schritte
1. Der naechtliche Reservierungslauf startet automatisch.
2. Es gibt einen automatischen Reservierungslauf fuer die Produktion.
3. Es gibt einen automatischen Reservierungslauf fuer den Verkauf.
4. Der Lauf verarbeitet die bereits angelegten Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende.
5. Das System fuehrt die tatsaechliche Reservierung anhand der Reservierungsregeln durch.
6. Das System erzeugt daraus eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen.
6. Das ERP-Fenster zeigt, welche naechtlichen Laeufe erfolgreich durchgelaufen sind.
7. Einkaufsleiter und Leiter Projektierung pruefen das ERP-Fenster regelmaessig, mindestens woechentlich.
8. Bei fehlenden oder fehlerhaften Nachtlaeufen wird an den ERP-Verantwortlichen eskaliert.
9. Bei fehlerhaften oder veralteten Reservierungen greift MW-002 bei Korrekturbedarf manuell ein.

## Entscheidungen und Regeln
- Regel / Logik: Input des Reservierungslaufs sind die bereits angelegten Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende.
- Regel / Logik: Massnahmen aus EK-010/EK-012 haben unmittelbaren Einfluss auf Reservierungen; offen ist, welche davon im naechtlichen Reservierungslauf verarbeitet werden.
- Regel / Logik: Die Reservierungswirkung der EK-010/EK-012-Massnahmen wird als Kombination aus MW-002, MW-003 und MW-004 abgebildet; MW-003 verarbeitet den naechtlichen Anteil.
- Regel / Logik: Nach Neubestellung oder Zusatzbestellung kann der Reservierungslauf auf Basis der neuen bzw. zusaetzlichen Versorgung wieder reservieren.
- Regel / Logik: Die tatsaechliche Reservierung erfolgt anhand der Reservierungsregeln.
- Regel / Logik: Output des Reservierungslaufs ist eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen.
- Regel / Logik: Es gibt getrennte naechtliche Reservierungslaeufe fuer Produktion und Verkauf.
- Regel / Logik: Fuer konkurrierende Bedarfe gibt es keine fachliche Prioritaetsregel. Wer zuerst kommt, gewinnt.
- Regel / Logik: Erfolgreiche naechtliche Laeufe sind in einem ERP-Fenster sichtbar.
- Fehlerregel: Bei fehlgeschlagenem Reservierungslauf wird auf den Reservierungslauf am Folgetag gewartet; eine manuelle Ersatzlogik ist nicht notwendig.
- Manuelle Ermessensentscheidungen: keine im automatischen Lauf.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Reservierungslauf fuer Produktion.
- Variante: Reservierungslauf fuer Verkauf.
- Fehlerfall: Lauf fehlt oder schlaegt fehl -> Eskalation an ERP-Verantwortlichen.
- Fehlerfall: Falsche oder veraltete Reservierungen -> manuelle Korrektur in MW-002.
- Medienbruch / Nebenliste: keine bekannt.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch?: noch offen
- Was war besonders?: noch offen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Laufstatus der naechtlichen Laeufe
- Fristen / SLA / Zielwerte: Lauf soll nachts erfolgreich durchlaufen
- Prozessfrequenz: taeglich, nachts
- Kontrollfrequenz: ERP-Fenster regelmaessig, mindestens woechentlich durch Einkaufsleiter und Leiter Projektierung

## Risiken, Probleme, Hinweise
- ERP-kritisch: Der automatische Lauf muss aus den bereits angelegten Reservierungen, Verkaufsauftraegen, Fertigungsauftraegen, Bestellungen und Lagerbestaenden nachvollziehbar eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen erzeugen.
- ERP-kritisch: Die Reservierungsregeln muessen im neuen ERP korrekt abgebildet oder bewusst ersetzt werden.
- ERP-kritisch: Rueckwirkungen aus EK-010/EK-012-Massnahmen auf Bestellungen, Termine oder Auftraege muessen im Reservierungslauf korrekt verarbeitet werden.
- ERP-kritisch: Ohne korrekten Lauf koennen Produktion oder Verkauf falsche Verfuegbarkeiten sehen.
- Hinweis: Detailregeln, welche konkreten Quellen bei Produktionsreservierungen verwendet werden, bleiben Vertiefungsthema.

## Offene Fragen
- Frage 1 (geklaert 2026-06-09): Es gibt einen naechtlichen Reservierungslauf fuer Produktion und einen fuer Verkauf.
- Frage 2 (geklaert 2026-06-09): Ein ERP-Fenster zeigt erfolgreiche naechtliche Laeufe.
- Frage 3 (geklaert 2026-06-09): Einkaufsleiter und Leiter Projektierung pruefen das ERP-Fenster regelmaessig, mindestens woechentlich.
- Frage 4 (geklaert 2026-06-10): Bei fehlgeschlagenem Reservierungslauf wird auf den Folgetagslauf gewartet; es gibt keine manuelle Ersatzlogik.
- Frage 5 (geklaert 2026-06-13): Input des Reservierungslaufs sind die bereits angelegten Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende.
- Frage 6 (geklaert 2026-06-13): Output ist eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen.
- Frage 7 (geklaert 2026-06-13): Die tatsaechliche Reservierung erfolgt anhand der Reservierungsregeln.
- Frage 8 (offen): Wo werden die Reservierungsregeln fachlich dokumentiert, und welche Regeltypen gibt es?
- Frage 9 (offen): Wie unterscheidet die aktualisierte Reservierungsliste fachlich zwischen Produktion und Verkauf?
- Frage 10 (geklaert 2026-06-15): Neubestellung und Zusatzbestellung koennen durch den Reservierungslauf wieder reserviert werden.
- Frage 11 (offen): Welche Detaildaten und Zeitpunkte nutzt MW-003 fuer die Wiederreservierung nach Neubestellung oder Zusatzbestellung?

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-13
- Statusbegruendung: Getrennte Nachtlaeufe fuer Produktion und Verkauf, Input bereits angelegte Reservierungen / Verkaufsauftraege / Fertigungsauftraege / Bestellungen / Lagerbestaende, Reservierung anhand der Reservierungsregeln, Output aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen, Laufkontrolle, Eskalation und Fehlerfall sind beschrieben.
- Naechster Vertiefungsschritt: Reservierungsregeln als eigene Regelgruppe dokumentieren.
