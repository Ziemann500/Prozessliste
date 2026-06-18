---
id: EK-034
abteilung: Einkauf
ebene: L3
cluster: Bedarf und Entstehung im Bestellvorschlag
prozessname: Bevorratung Einkauf und Produktion
status: beschrieben
vollstaendigkeit_pct: 98
owner_rolle: Einkauf
letzte_aktualisierung: 2026-06-10
---

# Bevorratung Einkauf und Produktion

## Kurzbild
- Zweck / Ergebnis: Bevorratung von Handelsware wird ueber Wiederbeschaffungszeit, Jahresverkauf und Reservierungslogik gesteuert
- In Scope: Einkaufsanteil des Prozesses "Bevorratung Einkauf und Produktion", Berechnung der Bevorratungsmenge, Pflege eines fiktiven Bevorratungsauftrags und Bestellausloesung bei Unterdeckung
- Out of Scope: Bevorratung der Produktion ueber Fertigungslose; dieser Teil gehoert zur Produktion

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bedarf und Entstehung im Bestellvorschlag
- E2E-Kontext: Procure2Stock
- Vorprozess(e): Automatisch aus ERP-Daten ermittelter Jahresverkauf / Verbrauchsdaten, Wiederbeschaffungszeit am bevorrateten Teil, naechtlicher Lauf zur Anpassung der Bevorratungsmenge, Reservierungslaeufe fuer Verkaufsauftraege
- Folgeprozess(e): EK-006 Bestellung erzeugen und ausloesen, MW-002 Reservierungen manuell verwalten und anlegen, MW-003 Naechtliche Reservierungslaeufe durchfuehren
- Trigger: Das System erkennt automatisch, dass mindestens 50 % der Bevorratungsmenge nach Reservierung fuer aktuelle Verkaufsauftraege nicht mehr auf dem Bevorratungsauftrag reserviert werden koennen

## Input
- Input 1: Jedes bevorratete Teil mit gepflegter Wiederbeschaffungszeit
- Input 2: Jahresverkauf des jeweiligen Teils, vollautomatisch aus ERP-Daten ermittelt
- Input 3: Bestehende Bestaende und Reservierungen fuer Verkaufsauftraege der naechsten 2 Monate
- Input 4: Fiktiver Verkaufsauftrag / Bevorratungsauftrag mit Liefertermin 2050

## Output
- Output 1: Berechnete Bevorratungsmenge je Teil
- Output 2: Reservierung freier Bestaende auf den Bevorratungsauftrag
- Output 3: Automatisch erkannte Unterdeckung mit angezeigter Wiederbeschaffungsmenge
- Output 4: Bestellung mit Liefertermin gemaess Wiederbeschaffungszeit, wenn die Unterdeckungsschwelle erreicht ist

## Rollen
- Hauptrolle / Owner: Einkauf
- Beteiligte Rollen: Einkaufsleiter / Einkaeufer
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Bericht "Bevorratung Einkauf und Produktion", fiktiver Verkaufsauftrag mit Liefertermin 2050, Reservierungen, Bestellung
- Wichtige Datenobjekte / Felder: Wiederbeschaffungszeit in Wochen, automatisch ermittelter Jahresverkauf, Bevorratungsmenge, Reservierungsmenge, Wiederbeschaffungsmenge, Liefertermin
- Relevante Stammdaten: Artikel / Handelsware, Wiederbeschaffungszeit

## Wesentliche Schritte
1. Fuer jedes bevorratete Teil ist eine Wiederbeschaffungszeit gepflegt.
2. Die Bevorratungsmenge wird berechnet: 2 mal Wiederbeschaffungszeit in Wochen, geteilt durch 52, multipliziert mit dem Jahresverkauf.
3. Die berechnete Bevorratungsmenge wird in einen fiktiven Verkaufsauftrag mit Liefertermin 2050 eingetragen.
4. Bestaende werden soweit moeglich zuerst fuer die Bereitstellungstermine der Verkaufsauftraege der naechsten 2 Monate reserviert.
5. Anschliessend freie Bestaende werden auf dem Bevorratungsauftrag reserviert.
6. Das System erkennt automatisch, wenn mindestens 50 % der Bevorratungsmenge nicht reserviert werden koennen.
7. Die Hoehe der Wiederbeschaffungsmenge wird angezeigt.
8. Die Wiederbeschaffungsmengen werden woechentlich ermittelt.
9. Einkauf fragt die Wiederbeschaffungsmengen an und beschafft sie.
10. Auf dieser Basis wird eine Bestellung angelegt.
11. Der Liefertermin der Bestellung entspricht der Wiederbeschaffungszeit.

## Entscheidungen und Regeln
- Abgrenzung: Bevorratung der Produktion wird durch Produktion mit Fertigungslosen gesteuert und hier nicht behandelt.
- Rechenregel Bevorratungsmenge: `(2 * Wiederbeschaffungszeit in Wochen / 52) * Jahresverkauf`.
- Jahresverkauf: Der Jahresverkauf ergibt sich vollautomatisch aus den ERP-Daten.
- Reservierungsregel: Verkaufsauftraege der naechsten 2 Monate haben Vorrang vor dem Bevorratungsauftrag.
- Bestellausloesung: Wenn mindestens 50 % der Bevorratungsmenge nicht auf dem Bevorratungsauftrag reserviert werden koennen, erkennt das System die Unterdeckung automatisch.
- Mengenanzeige: Die Hoehe der Wiederbeschaffungsmenge wird angezeigt und bildet die Grundlage fuer die Bestellung.
- Lieferterminregel: Der Liefertermin der Bestellung wird aus der Wiederbeschaffungszeit abgeleitet.
- Pflege der Wiederbeschaffungszeit: Einkauf ueberprueft alle paar Monate die Wiederbeschaffungszeit.
- Anpassung der Bevorratungsmenge: Die Bevorratungsmenge wird in einem naechtlichen Lauf mindestens woechentlich angepasst.
- Operative Beschaffung: Wiederbeschaffungsmengen werden woechentlich ermittelt, angefragt und beschafft.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante Produktion: Fertigungslose zur Auffuellung der Bevorratung werden von der Produktion gesteuert; kein Einkaufsprozess.
- Variante Einkauf: Handelswaren-Bevorratung wird vom Einkauf ueber denselben Bericht gesteuert.
- Ausnahme / Klaerfall: Fuer unplausibel wirkende automatisch ermittelte ERP-Daten zum Jahresverkauf gibt es keinen eigenen Klaerfall. Kritisch bleibt eine falsch gepflegte Wiederbeschaffungszeit.

## Konkretes Beispiel
- Referenzfall / Zeitraum: kein konkreter Beispielartikel durchgegangen
- Kurzablauf: Validierung am Beispiel wurde am 2026-06-10 nicht durchgefuehrt

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Wiederbeschaffungszeit in Wochen, Jahresverkauf, Bevorratungsmenge, Wiederbeschaffungsmenge, reservierbarer Anteil, nicht reservierbarer Anteil
- Prozessfrequenz: naechtlicher Lauf zur Anpassung der Bevorratungsmenge mindestens woechentlich; woechentliche Ermittlung, Anfrage und Beschaffung der Wiederbeschaffungsmengen; Pruefung der Wiederbeschaffungszeit alle paar Monate durch Einkauf

## Risiken, Probleme, Hinweise
- ERP-kritische Logik: Die automatische Ermittlung des Jahresverkaufs aus ERP-Daten, die Berechnung und naechtliche Anpassung der Bevorratungsmenge, die Prioritaet der Reservierungen, die automatische Unterdeckungserkennung, die Anzeige der Wiederbeschaffungsmenge, die woechentliche Ermittlung der Wiederbeschaffungsmengen und die 50-%-Schwelle muessen im neuen ERP korrekt abgebildet oder bewusst ersetzt werden.
- Risiko: Eine falsch gepflegte Wiederbeschaffungszeit erzeugt falsche Bevorratung.

## Offene Fragen
- Frage 1 (geklaert 2026-06-09): Produktions-Bevorratung ueber Fertigungslose ist Teil der Produktion und wird hier nicht behandelt.
- Frage 2 (geklaert 2026-06-09): Einkauf nutzt denselben Bericht, um die Bevorratung der Handelsware zu steuern.
- Frage 3 (geklaert 2026-06-09): Der Prozess / Bericht heisst "Bevorratung Einkauf und Produktion".
- Frage 4 (geklaert 2026-06-10): Menge und Zeitpunkt ergeben sich aus Wiederbeschaffungszeit, Jahresverkauf, Reservierung auf aktuelle Verkaufsauftraege und 50-%-Unterdeckung des Bevorratungsauftrags.
- Frage 5 (geklaert 2026-06-10): Der Prozess fuehrt bei Erreichen der 50-%-Schwelle zu einer Bestellung mit Liefertermin gemaess Wiederbeschaffungszeit.
- Frage 6 (geklaert 2026-06-10): Einkauf ueberprueft alle paar Monate die Wiederbeschaffungszeit. Der Jahresverkauf ergibt sich vollautomatisch aus den ERP-Daten.
- Frage 8 (geklaert 2026-06-10): Es gibt keine eigenen Klaerfaelle, wenn automatisch ermittelte ERP-Daten fuer den Jahresverkauf fachlich unplausibel wirken.
- Frage 7 (geklaert 2026-06-10): Die 50-%-Unterdeckung wird automatisch erkannt; die Hoehe der Wiederbeschaffungsmenge wird angezeigt.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-10
- Statusbegruendung: Pflichtfelder sind fuer die Inventur weitgehend gefuellt: Rechenregel, automatische Jahresverkaufsermittlung, Reservierungslogik, automatische Unterdeckungserkennung, Mengenanzeige, Taktung, Trigger, Output und Folgeprozess sind beschrieben. Keine offenen Klaerfaelle zur Jahresverkaufs-Datenbasis. Kein konkreter Beispielartikel validiert.
- Naechster Vertiefungsschritt: Fuer Abschluss/Validierung spaeter bei Bedarf konkreten Beispielartikel nachziehen
