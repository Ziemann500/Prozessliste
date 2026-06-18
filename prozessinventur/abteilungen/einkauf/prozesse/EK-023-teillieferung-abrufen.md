---
id: EK-023
abteilung: Einkauf
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Teillieferung vorab abrufen
status: beschrieben
vollstaendigkeit_pct: 76
owner_rolle: Einkaeufer
letzte_aktualisierung: 2026-06-15
---

# Teillieferung vorab abrufen

## Kurzbild
- Zweck / Ergebnis: Bei Fehlteilen wird eine Teilmenge frueher verfuegbar gemacht, wenn vollstaendige Vorziehung nicht moeglich ist
- In Scope: Teilmenge klaeren, Lieferant informieren, Bestellung bei Bedarf splitten, kleine Vorabmenge beschaffen
- Out of Scope: Vollstaendige Vorziehung der bestehenden Bestellung (EK-021); normale Neubestellung (EK-006)
- Abgrenzung: Gesamtmenge vorziehen gehoert zu EK-021; separate kleine Vorabbestellung wird ueber EK-006 ausgeloest; wenn keine Teilmenge moeglich ist, geht die Rueckmeldung an EK-012.

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Make2Stock, Order2Delivery
- Vorprozess(e): EK-012 Fehlteileliste / Fehlteile-Meeting
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-006 Bestellung erzeugen und ausloesen, wenn kleine Menge separat vorab bestellt wird
- Rueckmeldung: Wenn weder Vorziehung noch Teillieferung moeglich ist, wird EK-012 Fehlteilemanagement aktualisiert.
- Trigger: Fehlteile-Meeting oder akuter Fehlteilbedarf; in der Regel wird zuerst versucht, den Liefertermin insgesamt vorzuziehen

## Input
- Input 1: Bestehende Bestellung mit Gesamtmenge
- Input 2: Dringend benoetigte Teilmenge aus Fehlteile-Meeting oder Fehlteilklaerung
- Input 3: Rueckmeldung des Lieferanten, ob Gesamtmenge oder nur Teilmenge frueher lieferbar ist

## Output
- Output 1: Vorgezogener Liefertermin fuer Gesamtmenge oder Teilmenge
- Output 2: Ggf. gesplittete Bestellung mit Teilmenge frueher und Rest zu spaeterem Termin
- Output 3: Ggf. kleine separate Vorabbestellung bei Fehlteilen
- Output 4: Neue oder geaenderte AB fuer vorgezogene Lieferung / Teillieferung

## Rollen
- Hauptrolle / Owner: Einkaeufer
- Beteiligte Rollen: Lieferant, ggf. Produktion / Fehlteile-Meeting als Bedarfsmelder
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Bestellformular
- Wichtige Datenobjekte / Felder: Menge, Liefertermin, Bestellzeilen, Auftragsbestaetigung
- Relevante Stammdaten / Belege: Bestellung, Artikel, Lieferant

## Wesentliche Schritte
1. Fehlteilbedarf wird erkannt, typischerweise im Fehlteile-Meeting.
2. Einkauf versucht in der Regel zuerst, die bestehende Lieferung insgesamt vorzuziehen.
3. Wenn der Lieferant nur eine Teilmenge frueher liefern kann, wird die Bestellung gesplittet.
4. Wenn nur eine kleine Menge dringend benoetigt wird, wird diese haeufig separat vorab bestellt.
5. Liefertermin / Bestellzeile / separate Vorabbestellung werden in Navision gepflegt.
6. Neue oder geaenderte Auftragsbestaetigung wird nachgehalten.

## Entscheidungen und Regeln
- Standardregel: In der Regel wird der Liefertermin insgesamt vorgezogen (EK-021).
- Splitregel: Wenn nur ein Teil der Menge geliefert werden kann, wird gesplittet.
- Fehlteilregel: Kleine dringend benoetigte Mengen werden vorab bestellt, wenn dies moeglich und sinnvoll ist.
- Entscheidung durch: verantwortlicher Einkaeufer im Rahmen der Fehlteilklaerung.
- Rueckwirkungsregel: Teillieferung, Split oder separate Vorabbestellung veraendern die Versorgungslage im Fehlteilemanagement.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante A: Gesamtmenge kann vorgezogen werden -> EK-021.
- Variante B: Lieferant kann nur Teilmenge vorziehen -> Bestellung wird gesplittet.
- Variante C: Kleine Fehlteilmenge wird separat vorab bestellt, wenn dies moeglich und sinnvoll ist -> EK-006 / Eilbeschaffung.
- Ausnahme: Lieferant kann weder vorziehen noch Teilmenge liefern -> Rueckmeldung in Fehlteileklaerung / EK-012.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: Kein konkreter Einzelfall dokumentiert; fachliche Varianten wurden am 2026-06-10 beschrieben.

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Fehlteilmenge, benoetigte Teilmenge, Liefertermin, bestaetigte Teilmenge
- Prozessfrequenz: anlassbezogen bei Fehlteilen

## Risiken, Probleme, Hinweise
- ERP-kritisch: Split einer Bestellung bzw. separate Vorabbestellung muss im neuen ERP eindeutig gegen reine Terminvorziehung abgegrenzt werden.
- Kosten durch Teillieferung / Vorabbestellung sind noch nicht vertieft.

## Offene Fragen
- Frage 1 (geklaert 2026-06-10): Wenn nur Teile geliefert werden koennen, wird gesplittet.
- Frage 2 (offen, Vertiefung): Entstehen Mehrkosten durch Teillieferung oder separate Vorabbestellung, und wer traegt sie?
- Frage 3 (geklaert 2026-06-10): In der Regel wird zuerst der Liefertermin insgesamt vorgezogen; kleine Mengen werden bei Fehlteilen oft separat vorab bestellt.
- Frage 4 (geklaert 2026-06-15): Wenn weder Vorziehung noch Teillieferung moeglich ist, geht die Rueckmeldung an EK-012.
- Frage 5 (geklaert 2026-06-15): Eine separate Vorabbestellung wird gewaehlt, wenn sie moeglich und sinnvoll ist.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-10
- Statusbegruendung: Abgrenzung zu Lieferterminvorziehung, Splitfall und separater Vorabbestellung sind beschrieben. Kostenfrage bleibt Vertiefungsthema.
- Naechster Vertiefungsschritt: Bei Bedarf Kosten-/Freigabelogik fuer Teillieferung oder Vorabmenge klaeren
