---
id: MW-001
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
ebene: L3
cluster: Bedarf und Entstehung im Bestellvorschlag
prozessname: Planungslauf durchfuehren
status: beschrieben
vollstaendigkeit_pct: 82
owner_rolle: System / Materialwirtschaft
letzte_aktualisierung: 2026-06-15
---

# Planungslauf durchfuehren

## Kurzbild
- Zweck / Ergebnis: Der naechtliche Planungslauf ermittelt Bedarfe und stellt sie als Grundlage fuer den Bestellvorschlag bereit.
- In Scope: Naechtlicher Planungslauf, Ermittlung der Bedarfsspalten 0M bis 6M und Allzeitbedarf, Uebergabe an EK-001.
- Out of Scope: Anzeige und Bearbeitung einzelner Bestellvorschlaege in Navision, Bedarfsverteilung auf Einkaeufer, Mengenentscheidung, Anfrage und Bestellung.

## Einordnung
- Abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
- Ebene: L3
- Cluster: Bedarf und Entstehung im Bestellvorschlag
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): Bedarfserzeugung durch Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, bestehende Bestellungen, Lagerbestand, Wiederbeschaffungszeiten und Preisdatenbank
- Folgeprozess(e): EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen
- Trigger: Naechtlicher automatischer Planungslauf in Navision

## Input
- Input 1: Verkaufsauftraege
- Input 2: Fertigungsauftraege
- Input 3: Sicherheitsbestaende
- Input 4: Bestehende Bestellungen / offene Bestellmengen
- Input 5: Sonderbestellungen, sofern sie als Bedarf sichtbar werden
- Input 6: Lagerbestand
- Input 7: Wiederbeschaffungszeiten
- Input 8: Preisdatenbank

## Output
- Output 1: Bedarfsergebnis fuer den Bestellvorschlag
- Output 2: Zeitliche Bedarfsspalten 0M, 1M, 2M, 3M, 4M, 5M, 6M und Allzeitbedarf

## Rollen
- Hauptrolle / Owner: System / Materialwirtschaft
- Beteiligte Rollen: Einkaufsleiter, Leiter Projektierung, ERP-Verantwortlicher bei technischer Stoerung
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Planungslauf / Bestellvorschlagslogik, ERP-Fenster fuer erfolgreiche naechtliche Laeufe
- Wichtige Datenobjekte / Felder: Bedarf, Zeitraster-Spalten 0M bis 6M und Allzeitbedarf, Meldung zum letzten Planungslauf
- Relevante Stammdaten / Belege: Artikel, Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, bestehende Bestellungen, Lagerbestand, Wiederbeschaffungszeiten, Preisdatenbank

## Wesentliche Schritte
1. Der Planungslauf startet nachts automatisch.
2. Das System wertet Verkaufsauftraege, Fertigungsauftraege, Sicherheitsbestaende, bestehende Bestellungen, Lagerbestand, Wiederbeschaffungszeiten und Preisdatenbank aus.
3. Das System berechnet Bedarfe stueckgenau.
4. Das System stellt die Ergebnisse in den Spalten 0M, 1M, 2M, 3M, 4M, 5M, 6M und Allzeitbedarf bereit.
5. Das Ergebnis wird an EK-001 uebergeben, damit daraus Bestellvorschlaege angezeigt werden koennen.
6. Beim Oeffnen des Bestellvorschlags zeigt eine Meldung, wann der Planungslauf zuletzt gelaufen ist.
7. Zusaetzlich gibt es ein ERP-Fenster, in dem sichtbar ist, welche naechtlichen Laeufe erfolgreich durchgelaufen sind.

## Entscheidungen und Regeln
- Regel / Logik: Entscheidend fuer den Planungslauf sind Verkaufsauftraege, Bestellungen, Sicherheitsbestaende, Fertigungsauftraege, Lagerbestand, Wiederbeschaffungszeiten und Preisdatenbank.
- Regel / Logik: Der Bedarf wird stueckgenau berechnet.
- Regel / Logik: Das Ergebnis wird in den Spalten 0M bis 6M und Allzeitbedarf bereitgestellt.
- Regelverweis: Die detaillierte Berechnungslogik des Planungslaufs wird spaeter in der Regeldatenbank definiert und nicht in dieser Prozessbeschreibung ausformuliert.
- Manuelle Ermessensentscheidungen: keine in diesem Schritt.

## Varianten, Ausnahmen und Fehlerfaelle
- Ausnahme: Bestandsabweichungen koennen nachtraeglich neue Bedarfe erzeugen, ggf. mit Eilbedarf.
- Fehlerfall: Wenn der naechtliche Planungslauf fehlschlaegt oder nicht gelaufen ist, wird der ERP-Verantwortliche informiert. Er prueft die Ursache. In der Regel ist kein manueller Ersatzlauf notwendig; der Planungslauf laeuft in der naechsten Nacht wieder.
- Kontrolle: Beim Oeffnen des Bestellvorschlags ist der letzte Planungslauf ueber eine Meldung sichtbar; erfolgreiche naechtliche Laeufe koennen in einem ERP-Fenster kontrolliert werden.
- Regelmaessige Pruefung: Einkaufsleiter und Leiter Projektierung pruefen das ERP-Fenster mindestens woechentlich; der Bestellvorschlag selbst wird taeglich geoeffnet.
- Medienbruch / Nebenliste: keine bekannt.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch?: noch offen
- Was war besonders?: noch offen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: keine eigene Kennzahl dokumentiert
- Fristen / SLA / Zielwerte: keine eigene Frist dokumentiert
- Prozessfrequenz: taeglich, nachts

## Risiken, Probleme, Hinweise
- ERP-kritisch: Wenn der Planungslauf nicht korrekt laeuft, kann EK-001 keine belastbaren Bestellvorschlaege anzeigen.
- Hinweis: Materialwirtschaft und Einkauf gehoeren organisatorisch zusammen; MW-001 wird deshalb im Einkaufsbereich mitgefuehrt, aber fachlich von EK-001 getrennt.
- Hinweis: Der technische Fehlerfall ist bewusst nur auf Prozessebene beschrieben. Detailursachen gehoeren nicht in die Prozessinventur, solange sie keinen eigenen fachlichen Ablauf ausloesen.

## Offene Fragen
- Frage 1 (geklaert 2026-06-13): Der Planungslauf gehoert zur Materialwirtschaft.
- Frage 2 (geklaert 2026-06-13): Output sind die Spalten 0M bis 6M und Allzeitbedarf.
- Frage 3 (geklaert 2026-06-13): Wiederbeschaffungszeiten und Preisdatenbank sind sinnvoller Input / Datenbasis fuer den Planungslauf.
- Frage 4 (geklaert 2026-06-13): Die detaillierte Berechnungslogik wird spaeter in der Regeldatenbank definiert.
- Frage 5 (geklaert 2026-06-15): Der ERP-Verantwortliche prueft die Ursache. In der Regel laeuft der Planungslauf in der naechsten Nacht wieder; eine manuelle Ersatzplanung ist nicht als Regelablauf dokumentiert.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-13
- Statusbegruendung: Trigger, zentrale Inputs einschliesslich Wiederbeschaffungszeiten und Preisdatenbank, Outputspalten, Uebergabe an EK-001, Kontrolle, Fehlerfall mit Ursachenpruefung und Abgrenzung der Berechnungslogik zur spaeteren Regeldatenbank sind beschrieben.
- Naechster Vertiefungsschritt: Berechnungslogik spaeter in der Regeldatenbank erfassen; fuer die Inventur ist MW-001 aktuell ausreichend beschrieben.
