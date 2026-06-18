---
id: EK-024
abteilung: Einkauf
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Bestellposition stornieren
status: beschrieben
vollstaendigkeit_pct: 72
owner_rolle: Einkaeufer
letzte_aktualisierung: 2026-06-15
---

# Bestellposition stornieren

## Kurzbild
- Zweck / Ergebnis: Eine bereits ausgeloeste Bestellposition wird storniert, wenn sie nicht mehr benoetigt wird oder nicht sinnvoll weitergefuehrt werden kann
- In Scope: Entscheidung durch Einkaeufer, Stornierung in Navision, Kommunikation mit Lieferant
- Out of Scope: Storno eines Reservierungspostens bei Fertigungsauftrags- oder Verkaufsauftragsverschiebung; dieser Pfad gehoert zu EK-012/MW-002/MW-004. Rahmenbestellung-Storno mit eigener Stornologik gehoert zu EK-017.

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Make2Stock, Order2Delivery, Procure2Stock
- Vorprozess(e): Bedarf entfaellt, Fertigungsauftrag oder Kundenauftrag wird geaendert/storniert, Projekt aendert sich, AB-Abweichung aus EK-008
- Folgeprozess(e): Ggf. EK-006 Neubestellung bei anderem Lieferanten; ggf. EK-012 Fehlteileklaerung, wenn Storno Ersatzbedarf ausloest
- Trigger: Bestehende Bestellposition soll nicht mehr oder nicht wie urspruenglich bestellt weiterlaufen
- Abgrenzung: EK-024 storniert eine Bestellposition in Navision. Wenn eine Verschiebung wegen vorhandener Reservierungsposten blockiert wird, wird kein Beleg storniert, sondern ein Reservierungsposten; das ist nicht EK-024.

## Input
- Input 1: Bestehende Bestellung / Bestellposition
- Input 2: Grund fuer Storno, z. B. Bedarfswegfall, Projekt-/Fertigungsauftragsaenderung oder Lieferantenproblem
- Input 3: Ggf. Rueckmeldung / AB-Abweichung des Lieferanten

## Output
- Output 1: Stornierte Bestellposition in Navision
- Output 2: Lieferant ist ueber Storno informiert
- Output 3: Ggf. Neubestellung oder weitere Klaerung bei Ersatzbedarf

## Rollen
- Hauptrolle / Owner: Einkaeufer
- Beteiligte Rollen: Bedarfstraeger bei Rueckfrage, ggf. Lieferant
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Bestellformular
- Wichtige Datenobjekte / Felder: Bestellnummer, Bestellposition, Artikel, Menge, Liefertermin, Stornostatus / stornierte Position
- Relevante Stammdaten / Belege: Bestellung, Artikel, Lieferant, Auftragsbestaetigung

## Wesentliche Schritte
1. Stornobedarf entsteht, z. B. durch Bedarfswegfall, Projekt-/Fertigungsauftragsaenderung oder Lieferantenproblem.
2. Der Einkaeufer entscheidet, ob die Bestellposition storniert wird.
3. Der Einkaeufer fuehrt die Stornierung in Navision durch.
4. Der Lieferant wird ueber die Stornierung informiert.
5. Falls weiterhin Bedarf besteht, wird ggf. eine Neubestellung oder weitere Klaerung angestossen.

## Entscheidungen und Regeln
- Entscheidungsrolle: Der Einkaeufer entscheidet im Normalfall ueber das Storno.
- Systemregel: Die Stornierung wird in Navision durchgefuehrt.
- Objektregel: Storno-Objekt in EK-024 ist die Bestellposition, nicht der Reservierungsposten.
- Abgrenzung: Rahmenbestellungen und deren Stornoregeln laufen ueber EK-017.
- Abgrenzung Reservierung: Reservierungsposten-Storno bei FA-/VA-Verschiebung gehoert zu EK-012/MW-002/MW-004.
- Detailregeln zu Stornokosten / Lieferantenbedingungen gehoeren spaeter in die Regeldokumentation, wenn relevant.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante A: Bedarf entfaellt vollstaendig -> Bestellposition wird storniert.
- Variante B: Lieferant kann nicht liefern oder AB weicht wesentlich ab -> Einkaeufer entscheidet ueber Storno oder Alternative.
- Variante C: Weiterhin Bedarf, aber anderer Lieferant sinnvoll -> Storno plus Neubestellung.
- Ausnahme: Storno nicht akzeptiert oder Stornokosten entstehen -> Vertiefung / Regeldokumentation offen.
- Kein EK-024-Fall: Ein Reservierungsposten muss wegen FA-/VA-Verschiebung storniert werden -> EK-012/MW-002/MW-004.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: Kein konkreter Einzelfall dokumentiert; Entscheidung und Navision-Abbildung wurden am 2026-06-10 bestaetigt.

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: tbd
- Prozessfrequenz: anlassbezogen

## Risiken, Probleme, Hinweise
- ERP-kritisch: Stornierte Bestellpositionen muessen im neuen ERP eindeutig vom offenen Bedarf und vom Bestellvorschlag entkoppelt sein.
- Offene Vertiefung: Umgang mit Stornokosten oder nicht akzeptierter Stornierung.

## Offene Fragen
- Frage 1 (offen, Vertiefung): Gibt es Stornobedingungen mit Lieferanten und ab wann fallen Stornokosten an?
- Frage 2 (geklaert 2026-06-10): Die Stornierung wird in Navision durchgefuehrt.
- Frage 3 (geklaert 2026-06-10): Der Einkaeufer entscheidet im Normalfall, ob storniert wird.
- Frage 4 (geklaert 2026-06-15): EK-024 storniert eine Bestellposition; der Storno eines Reservierungspostens gehoert zu EK-012/MW-002/MW-004.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-10
- Statusbegruendung: Entscheidungsrolle, Systemabbildung und Grundablauf sind beschrieben. Stornokosten bleiben Vertiefungsthema.
- Naechster Vertiefungsschritt: Stornokosten / nicht akzeptiertes Storno und klaren Prozessstart fuer eine spaetere BPMN-Modellierung klaeren
