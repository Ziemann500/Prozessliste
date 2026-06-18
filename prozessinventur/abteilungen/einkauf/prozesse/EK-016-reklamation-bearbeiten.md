---
id: EK-016
abteilung: Einkauf
ebene: L3
cluster: Reklamationen, Sonderfaelle und Abweichungen
prozessname: Reklamation bearbeiten
status: beschrieben
vollstaendigkeit_pct: 98
owner_rolle: Einkaeufer
letzte_aktualisierung: 2026-06-09
---

# Reklamation bearbeiten

## Kurzbild
- Zweck / Ergebnis: Fehlerhafte oder falsch gelieferte Ware wird beim Lieferanten reklamiert; Ruecksendung mit RMA, Nachbesserung, Ablehnung oder Gutschrift wird abgewickelt und abgeschlossen
- In Scope: Maengelmeldung empfangen, Reklamation anlegen, RMA-Nummer beim Lieferanten anfordern, Ruecksendung koordinieren, Lieferantenentscheidung bearbeiten, Ersatzlieferungsbestellung anlegen, Gutschrift oder Ablehnung erfassen, Falschlieferungen und Transportschaeden im selben Prozess behandeln, Reklamation bis Abschluss offen halten
- Out of Scope: Qualitaetspruefung im Wareneingang (Lager), Buchung der Gutschrift (Buchhaltung)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Reklamationen, Sonderfaelle und Abweichungen
- E2E-Kontext: Procure2Stock, Make2Stock, Repair&Return
- Vorprozess(e): Wareneingangs-Qualitaetspruefung (Lager) oder Maengelfeststellung in der Produktion
- Folgeprozess(e): EK-006 Bestellung erzeugen (bei Ersatzlieferung), Lager / Wareneingang (Eingang Ersatzlieferung), Technik / GL (Bewertung abgelehnter Reklamation), Buchhaltung (Gutschrift, Verrechnung mit Eingangsrechnung)
- Trigger: Maengelmeldung aus der Produktion oder aus der Wareneingangspruefung

## Input
- Input 1: Maengelmeldung von Lager oder Produktion
- Input 2: Betroffene Bestellung und Lieferant in Navision
- Input 3: RMA-Nummer des Lieferanten fuer die Ruecksendung
- Input 4: Lieferantenreaktion: Nachbesserung, Ablehnung oder Gutschrift
- Input 5: Entscheidung von Technik und GL, ob eine Ablehnung akzeptiert wird
- Input 6: Lieferung der Ersatz- bzw. nachgebesserten Ware
- Input 7: Transportschadenmeldung bzw. Annahmeverweigerung bei sichtbarem Transportschaden

## Output
- Output 1: Reklamation in Navision angelegt
- Output 2: Ruecksendung in Navision dokumentiert
- Output 3: RMA-Nummer fuer Ruecksendung beim Lieferanten angefordert / erhalten
- Output 4: Lieferantenentscheidung bearbeitet: Nachbesserung, Ablehnung oder Gutschrift
- Output 5: Bestellung fuer Ersatzlieferung angelegt, wenn Nachbesserung bzw. Ersatzlieferung erwartet wird
- Output 6: Gutschrift in Navision auf der Reklamation mit Betrag erfasst
- Output 7: Ablehnung in der Reklamation mit Betrag 0 erfasst, falls akzeptiert
- Output 8: Ersatzlieferung geht mit richtigem Wert in den Bestand ein
- Output 9: Gutschrift wird mit der Eingangsrechnung verrechnet
- Output 10: Reklamation bleibt offen, bis sie abgeschlossen ist
- Output 11: Reklamation wird nach Lieferung und Buchung abgeschlossen
- Output 12: Transportschaden im Reklamationsprozess behandelt; im besten Fall Annahme verweigert
- Output 13: Gutschrift durch Einkaeufer auf Betrag, Artikel und Reklamationsbezug geprueft

## Rollen
- Hauptrolle / Owner: Einkaeufer
- Beteiligte Rollen: Lager (physische Ruecksendung und Wareneingang Ersatzlieferung), Buchhaltung (Gutschrift-Verarbeitung / Verrechnung mit Eingangsrechnung), Produktion bei Maengelfeststellung, Technik und GL bei Ablehnung
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision Reklamationsmaske, Ruecksendedokument, Bestellung
- Wichtige Datenobjekte / Felder: Reklamationsnummer, Maengelart, Forderung, Ruecksendestatus, Gutschriftsbetrag, Reklamationsbetrag, Reklamationsstatus
- Relevante Stammdaten: Lieferant, Artikel, Bestellung, Ersatzlieferungsbestellung, Eingangsrechnung

## Wesentliche Schritte
1. Maengelmeldung aus Produktion oder Wareneingangspruefung geht beim Einkaeufer ein.
2. Einkaeufer legt Reklamation in Navision an.
3. Maengelmeldung geht an den Lieferanten mit Bitte um RMA-Nummer fuer die Ruecksendung.
4. Bei Ruecksendung: Navision-Ruecksendedokument erstellen, Lager wickelt physische Ruecksendung ab.
5. Lieferant prueft / entscheidet ueber weitere Behandlung.
6. Lieferant bessert Teile nach, lehnt Reklamation ab oder gibt eine Gutschrift.
7. Bei Nachbesserung bzw. erwarteter Nachbesserung wird eine Bestellung fuer die Ersatzlieferung angelegt.
8. Bei Gutschrift wird in der Reklamation eine Gutschrift mit Betrag gebucht.
9. Bei Ablehnung entscheiden Technik und GL gemeinsam, ob die Ablehnung akzeptiert wird.
10. Bei akzeptierter Ablehnung wird die Reklamation mit Betrag 0 erfasst.
11. Bei Nachbesserung / Ersatzlieferung bleibt die Reklamation bis zur Lieferung offen.
12. Nach Lieferung werden Bestellung und Gutschrift gebucht, damit der Artikel mit richtigem Wert eingeht.
13. Die Gutschrift wird mit der Eingangsrechnung verrechnet.
14. Transportschaeden laufen ueber denselben Reklamationsprozess.
15. Im besten Fall wird die Annahme bei sichtbarem Transportschaden verweigert.
16. Einkaeufer prueft, ob die Gutschrift korrekt ist.
17. Reklamation bleibt offen, solange der Abschluss noch nicht erreicht ist.
18. Reklamation wird erst nach Abschluss beendet.

## Entscheidungen und Regeln
- Entscheidung / Lieferantenreaktion: Nachbesserung, Ablehnung oder Gutschrift.
- Entscheidung / Ablehnung: Technik und GL entscheiden gemeinsam, ob eine Ablehnung akzeptiert wird.
- Prozessregel: Eine Reklamation wird erst nach Abschluss beendet.
- Prozessregel: Erwartete Gutschriften werden dadurch nachgehalten, dass die Reklamation offen bleibt.
- Prozessregel: Fuer Ruecksendung wird beim Lieferanten eine RMA-Nummer angefordert.
- Prozessregel: Bei Gutschrift wird ein Betrag in der Reklamation gebucht; bei akzeptierter Ablehnung wird Betrag 0 gebucht.
- Prozessregel: Bei Nachbesserung / Ersatzlieferung wird erst nach Lieferung abgeschlossen, weil dann Bestellung und Gutschrift gebucht werden und der Artikel mit richtigem Wert eingeht.
- Prozessregel: Die Gutschrift wird mit der Eingangsrechnung verrechnet.
- Prozessregel: Transportschaeden werden im selben Reklamationsprozess behandelt.
- Prozessregel: Falschlieferungen laufen normal ueber den Reklamationsprozess.
- Prozessregel: Bei sichtbarem Transportschaden wird im besten Fall die Annahme verweigert.
- Prozessregel: Der Einkaeufer prueft die Gutschrift auf Betrag, Artikel und Bezug zur Reklamation.
- Regelverweis: Detailregeln zur Bewertung von Nachbesserung, Ablehnung, Gutschrift oder Ersatz gehoeren spaeter in die Regeldatenbank.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante A: Maengelfeststellung im Wareneingang (Lager meldet)
- Variante B: Maengelfeststellung in der Produktion (Produktion meldet)
- Variante C: Ruecksendung mit RMA-Nummer
- Variante D: Nachbesserung durch Lieferant
- Variante E: Ablehnung der Reklamation durch Lieferant
- Variante F: Gutschrift durch Lieferant
- Variante G: Ersatzlieferungsbestellung bei erwarteter Nachbesserung
- Variante H: Abschluss nach Lieferung, Buchung von Bestellung und Gutschrift
- Ausnahme: Transportschaeden - gleicher Reklamationsprozess; im besten Fall Annahme verweigern
- Ausnahme: Falschlieferung - gleicher Reklamationsprozess
- Ausnahme: Reklamation bleibt offen, solange Abschluss aussteht

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch? Start ueber Maengelmeldung, RMA-Anfrage beim Lieferanten, Reklamation bleibt bis Abschluss offen
- Was war besonders? Lieferant kann nachbessern, ablehnen oder Gutschrift geben

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: offene Reklamationen
- Fristen / SLA / Zielwerte: noch offen
- Prozessfrequenz: anlassbezogen

## Risiken, Probleme, Hinweise
- Pain Points: kein konkreter Referenzfall dokumentiert
- bekannte Qualitaetsprobleme: noch offen
- Vermutete Luecken in der Beschreibung: konkreter Referenzfall fuer Validierung

## Offene Fragen
- Frage 1 (geklaert 2026-06-08): Ja, Monitoring erfolgt ueber offene Reklamation; Reklamation wird erst nach Abschluss beendet.
- Frage 2 (teilweise geklaert 2026-06-08): Reklamation startet mit Maengelmeldung aus Produktion oder Wareneingangspruefung; RMA-Nummer wird beim Lieferanten angefordert; Lieferant kann nachbessern, ablehnen oder Gutschrift geben.
- Frage 3 (teilweise geklaert 2026-06-08): Bei erwarteter Nachbesserung wird eine Bestellung fuer Ersatzlieferung angelegt; bei Gutschrift wird eine Gutschrift mit Betrag gebucht; bei akzeptierter Ablehnung wird mit Betrag 0 gebucht; Technik und GL entscheiden, ob Ablehnung akzeptiert wird.
- Frage 4 (geklaert 2026-06-08): Bei Nachbesserung / Ersatzlieferung wird erst nach Lieferung geschlossen, da dann Bestellung und Gutschrift gebucht werden; nur so geht der Artikel mit richtigem Wert ein. Die Gutschrift wird mit der Eingangsrechnung verrechnet.
- Frage 5 (geklaert 2026-06-08): Transportschaeden laufen ueber denselben Reklamationsprozess; im besten Fall wird die Annahme verweigert.
- Frage 6 (geklaert 2026-06-08): Der Einkaeufer prueft, ob die Gutschrift korrekt ist (Betrag, Artikel, Bezug zur Reklamation).
- Frage 7 (geklaert 2026-06-09): Falschlieferungen laufen normal ueber Reklamationen.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-08
- Statusbegruendung: Start ueber Maengelmeldung, RMA-Anforderung beim Lieferanten, Ruecksendung, Lieferantenreaktionen, Ersatzlieferungsbestellung, Gutschrift- und Ablehnungsbuchung, Entscheidungsrolle Technik / GL bei Ablehnung, Abschluss nach Lieferung mit Wertlogik, Transportschaeden, Falschlieferungen und Gutschriftpruefung beschrieben; nur konkreter Referenzfall fuer Validierung offen
- Naechster Vertiefungsschritt: konkreten Referenzfall fuer Validierung aufnehmen
