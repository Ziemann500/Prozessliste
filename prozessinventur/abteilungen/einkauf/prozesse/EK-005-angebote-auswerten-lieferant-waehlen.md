---
id: EK-005
abteilung: Einkauf
ebene: L3
cluster: Lieferanten- und Herstellerauswahl
prozessname: Angebote auswerten und Lieferant auswaehlen
status: beschrieben
vollstaendigkeit_pct: 98
owner_rolle: Einkaeufer
letzte_aktualisierung: 2026-06-15
---

# Angebote auswerten und Lieferant auswaehlen

## Kurzbild
- Zweck / Ergebnis: Aus den eingegangenen und in der Preisdatenbank verfuegbaren Angeboten wird der Lieferant oder eine Aufteilung festgelegt; vorher prueft der Einkaeufer ueber das Feld "Menge in Anfrage", ob noch Angebote fehlen.
- In Scope: Drilldown auf offene Anfragen pruefen, fehlende Angebote je Lieferant bewerten, warten oder Anmahnung ausloesen, Systemvorschlag pruefen, auffaellige Preise erkennen, ggf. nachverhandeln, Entscheidung treffen, ggf. Splittung
- Out of Scope: Anfrageerstellung (EK-004), Preisdatenimport (EK-015), Bestellausloesung (EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Lieferanten- und Herstellerauswahl
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-004 Anfragen erstellen und versenden; EK-015 Angebotspreise erfassen
- Folgeprozess(e): EK-006 Bestellung erzeugen und ausloesen
- Trigger: Im Bestellvorschlag steht eine Position zur Angebotsauswertung an; das Feld "Menge in Anfrage" zeigt, ob noch offene Anfragemengen vorhanden sind.

## Input
- Input 1: Eingegangene / importierte Angebote aus der Preisdatenbank
- Input 2: Feld "Menge in Anfrage" im Bestellvorschlag
- Input 3: Drilldown auf alle offenen Anfragen mit Lieferantenbezug
- Input 4: Preise, Lieferzeiten, VPE, MOQ und Staffelpreise
- Input 5: Systemvorschlag (bester Preis mit rechtzeitiger Lieferzeit)
- Input 6: Ggf. per Mail weitergeleitete Zusatzbedingungen aus EK-015

## Output
- Output 1: Ausgewaehlter Lieferant oder Aufteilung auf mehrere Lieferanten
- Output 2: Festgelegte Menge je Lieferant
- Output 3: Entscheidung, ob bei fehlenden Angeboten gewartet oder angemahnt wird
- Output 4: Ggf. Nachverhandlung bei deutlich zu teurem Angebot
- Output 5: Nachverhandeltes Ergebnis ist in die Preisdatenbank eingetragen

## Rollen
- Hauptrolle / Owner: Einkaeufer
- Beteiligte Rollen: Einkaufsleiter bei Unsicherheit oder grossen Abweichungen
- Externe Partner: Lieferant bei Nachverhandlung

## Systeme und Daten
- Systeme / Masken / Listen: Navision Bestellvorschlag, Drilldown aus Feld "Menge in Anfrage", Angebotsmaske / Preisdatenbank, E-Mail
- Wichtige Datenobjekte / Felder: "Menge in Anfrage", offene Anfrage je Lieferant, Angebotspreis, Lieferzeit, VPE, MOQ, Preisstaffel, Systemvorschlag, Anfrage bearbeitet
- Relevante Stammdaten: Lieferantenteil, Herstellerteil, Preiszeilen

## Wesentliche Schritte
1. Einkaeufer sieht im Bestellvorschlag das Feld "Menge in Anfrage".
2. Ueber den Drilldown oeffnet der Einkaeufer die offenen Anfragen zu dieser Menge.
3. Im Drilldown prueft der Einkaeufer, fuer welche Lieferanten noch Angebote fehlen.
4. Der Einkaeufer entscheidet, ob auf fehlende Angebote gewartet werden muss oder ob eine Anmahnung erforderlich ist.
5. Wenn nicht gewartet werden muss bzw. ausreichend Angebote vorliegen, prueft der Einkaeufer die verfuegbaren Angebote in Navision.
6. Systemvorschlag wird gesichtet: guenstigster Preis mit rechtzeitiger Lieferzeit.
7. Auffaellig hohe Preise koennen in der Auswertung sichtbar werden.
8. Bei deutlich zu teurem Preis wird ggf. mit dem Lieferanten schriftlich oder muendlich nachverhandelt.
9. Das Ergebnis der Nachverhandlung wird in die Preisdatenbank eingetragen.
10. Einkaeufer entscheidet, ob er dem Systemvorschlag folgt oder abweicht.
11. Ggf. wird die Menge auf mehrere Lieferanten aufgeteilt.
12. Bei Splittung werden zwei Bestellungen durchgefuehrt.

## Entscheidungen und Regeln
- Entscheidung 1: Fehlen im Drilldown noch Angebote von relevanten Lieferanten?
- Entscheidung 2: Muss auf fehlende Angebote gewartet werden oder wird angemahnt?
- Entscheidung 3: Systemvorschlag akzeptieren oder manuell abweichen?
- Entscheidung 4: Gesamtmenge bei einem Lieferanten oder Aufteilung?
- Entscheidung 5: Bei deutlich teurem Preis nachverhandeln oder trotzdem akzeptieren?
- Regel / Logik: Das Feld "Menge in Anfrage" im Bestellvorschlag zeigt offene Anfragemengen; ueber den Drilldown sind alle offenen Anfragen und die betroffenen Lieferanten sichtbar.
- Regel / Logik: Der Einkaeufer prueft im Drilldown, fuer welche Lieferanten Angebote fehlen.
- Regel / Logik: Der Einkaeufer entscheidet, ob auf fehlende Angebote gewartet werden muss oder ob eine Anmahnung erforderlich ist.
- Regel / Logik: Fehlerhafte Preise werden nicht systematisch erkannt.
- Regel / Logik: Wenn der Preis zum Nachteil des Lieferanten falsch ist, meldet sich vermutlich der Lieferant.
- Regel / Logik: Wenn ein Preis zum Nachteil von Boening falsch ist, wird er moeglicherweise nicht erkannt.
- Regel / Logik: Deutlich teurere Preise fallen in der Angebotsauswertung auf und koennen zu Nachverhandlung fuehren.
- Regel / Logik: Nachverhandlung kann schriftlich oder muendlich erfolgen.
- Regel / Logik: Das Ergebnis der Nachverhandlung wird in die Preisdatenbank eingetragen.
- Regel / Logik: Die Person, die nachverhandelt, traegt das Ergebnis in die Preisdatenbank ein; in der Regel ist das der verantwortliche Einkaeufer.
- Regel / Logik: Muendliche Nachverhandlungen werden nicht separat dokumentiert.
- Regel / Logik: Offene Anfragen werden durch nochmaliges Versenden der Anfrage angemahnt.
- Hinweis: Das erneute Versenden offener Anfragen funktioniert in der Praxis gut.
- Regel / Logik: Abweichungen vom Systemvorschlag werden nicht dokumentiert.
- Regel / Logik: Bei einer Splittentscheidung werden zwei Bestellungen durchgefuehrt.
- Manuelle Ermessensentscheidungen: Lieferantentreue, Qualitaetserfahrung, Lieferrisiko, Dringlichkeit, Preisauffaelligkeit

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Splittung - Teilmenge dringend beim schnellen Lieferanten, Rest beim guenstigsten; Umsetzung durch zwei Bestellungen
- Ausnahme: Relevantes Angebot fehlt noch -> Einkaeufer entscheidet Warten oder EK-011 Angebots-Anmahnung
- Ausnahme: Kein Angebot eingegangen -> offene Anfrage wird durch nochmaliges Versenden angemahnt
- Ausnahme: Alle Angebote zu teuer oder zu lange Lieferzeit - tbd
- Risiko: Fehlerhafte Preise zugunsten des Lieferanten koennen unentdeckt bleiben

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall genannt
- Was war typisch? Systemvorschlag und Preis-/Lieferzeitvergleich
- Was war besonders? Auffaellig teurer Preis kann Nachverhandlung ausloesen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Angebotspreis, Lieferzeit, ggf. Preisabweichung gegen Erwartung / Historie
- Fristen / SLA / Zielwerte: noch offen
- Prozessfrequenz: bedarfsbezogen nach Angebotsruecklauf

## Risiken, Probleme, Hinweise
- Pain Points: keine systematische Plausibilisierung importierter Preisdaten
- bekannte Qualitaetsprobleme: Preisfehler zugunsten des Lieferanten koennen unentdeckt bleiben
- Vermutete Luecken in der Beschreibung: keine zentrale Luecke fuer Inventur; Validierung mit konkretem Beispiel steht noch aus

## Offene Fragen
- Frage 1: Nach welchen Kriterien entscheidet der Einkaeufer, ob auf fehlende Angebote gewartet oder angemahnt wird?
- Frage 2: Gibt es eine Dokumentationspflicht fuer Abweichungen vom Systemvorschlag?
- Frage 3: Wie wird die Splittentscheidung im System erfasst?
- Frage 4: Wer traegt das Ergebnis der Nachverhandlung in die Preisdatenbank ein?
- Frage 5: Konkretes Beispiel fuer eine Angebotsauswertung / Nachverhandlung noch offen

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-07
- Statusbegruendung: Feld "Menge in Anfrage" mit Drilldown auf offene Anfragen, Pruefung fehlender Angebote je Lieferant, Entscheidung Warten oder Anmahnen, Input aus Preisdatenbank, Systemvorschlag, Preisauffaelligkeit, Risiko fehlerhafter Preise, schriftliche/muendliche Nachverhandlung, fehlende separate Dokumentation muendlicher Nachverhandlung, Eintrag des Nachverhandlungsergebnisses durch den nachverhandelnden Einkaeufer, Anmahnung offener Anfragen, fehlende Dokumentation von Abweichungen vom Systemvorschlag und Splittung ueber zwei Bestellungen beschrieben
- Naechster Vertiefungsschritt: Konkretes Beispiel fuer Validierung aufnehmen
