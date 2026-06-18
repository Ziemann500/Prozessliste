---
id: EK-021
abteilung: Einkauf
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Liefertermin vorziehen
status: beschrieben
vollstaendigkeit_pct: 55
owner_rolle: Einkaeuferin
letzte_aktualisierung: 2026-06-15
---

# Liefertermin vorziehen

## Kurzbild
- Zweck / Ergebnis: Ein bereits bestaetigter Liefertermin wird beim Lieferanten frueher angefordert.
- In Scope: neuen Termin in Bestellung eintragen, Kommunikation mit Lieferant, AB-Bedarf pruefen.
- Out of Scope: Erstbestellung (EK-006), Teillieferung / Split einer Teilmenge (EK-023), Massnahmenbewertung im Fehlteilemanagement (EK-012).
- Abgrenzung: EK-021 betrifft die vollstaendige Vorziehung der Gesamtmenge. Wenn nur eine Teilmenge frueher moeglich ist, geht der Pfad zu EK-023. Wenn keine Vorziehung moeglich ist, wird EK-012 aktualisiert.
- Rollenabgrenzung: Termine vorziehen wird von der Einkaeuferin durchgefuehrt.
- Rueckmeldung an EK-012: Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin; im Fehlteilemanagement muessen Massnahmen ergriffen werden.

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Make2Stock, Order2Delivery, ETO
- Vorprozess(e): EK-012 Fehlteileliste / Fehlteile-Meeting; EK-010 bei Fehlteil, der noch nicht ueberfaellig ist
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-023 Teillieferung vorab abrufen, wenn nur Teilmenge frueher moeglich ist; EK-012 bei Nicht-Machbarkeit
- Trigger: Fehlteile-Meeting oder akuter Fehlteilbedarf identifiziert kritisches Teil mit zu spaetem Liefertermin

## Input
- Input 1: Bestehende Bestellung mit zu spaetem Termin
- Input 2: Fehlteillage / Bedarfstermin aus Fehlteilemanagement
- Input 3: Rueckmeldung des Lieferanten zur Vorziehbarkeit

## Output
- Output 1: Neuer Termin ist in der Bestellung eingetragen
- Output 2: Bei muendlicher Zusage keine aktive AB-Anforderung; sonst ggf. neue oder geaenderte AB vom Lieferanten
- Output 3: Ggf. Rueckmeldung an EK-023 oder EK-012; bei Nicht-Machbarkeit gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen

## Rollen
- Hauptrolle / Owner: Einkaeuferin
- Beteiligte Rollen: Lieferant, ggf. Fehlteilemanagement
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Bestellformular
- Wichtige Datenobjekte / Felder: Liefertermin, Menge, AB-Nummer, Bedarfstermin, Lieferantenrueckmeldung
- Relevante Stammdaten / Belege: Bestellung, Artikel, Lieferant, Auftragsbestaetigung

## Wesentliche Schritte
1. Fehlteilbedarf oder kritischer Bedarf mit zu spaetem Liefertermin wird erkannt.
2. Einkaeuferin kontaktiert Lieferanten per Telefon oder Mail.
3. Lieferant meldet, ob die Gesamtmenge frueher lieferbar ist.
4. Wenn die Gesamtmenge frueher lieferbar ist, traegt die Einkaeuferin den neuen Termin in die Bestellung ein.
5. Wenn der Lieferant den neuen Termin muendlich zusagt, wird keine AB aktiv angefordert.
6. Andere AB-Faelle werden ggf. ueber EK-008 nachgehalten.
7. Bestellung wird nur erneut versendet, wenn der Lieferant es verlangt.
8. Wenn nur eine Teilmenge frueher moeglich ist, wird EK-023 angestossen.
9. Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin und EK-012 Fehlteilemanagement muss Massnahmen ergreifen.

## Entscheidungen und Regeln
- Entscheidungsrolle: Die Einkaeuferin klaert und entscheidet im Rahmen der Fehlteilklaerung.
- Entscheidungslogik: Gesamtmenge frueher moeglich -> EK-021 fortsetzen; nur Teilmenge frueher moeglich -> EK-023; keine Vorziehung moeglich -> EK-012.
- Nicht-Machbarkeit: Wenn kein neuer Termin erreicht wird, entscheidet EK-012 die weiteren Massnahmen.
- Massnahmenprioritaet EK-012: Material beschaffen, wo immer moeglich; erst wenn das nicht moeglich ist, Termine verschieben. Bei Fertigung zuerst Produktion und in der Folge Vertrieb oder Projektierung; bei Handelsware direkt Verkaufsauftrag.
- Dokumentationsregel: Der zugesagte neue Termin wird in die Bestellung eingetragen.
- AB-Regel: Wenn der Lieferant muendlich zusagt, wird keine AB aktiv angefordert.
- Bestellversandregel: Bestellung wird nur erneut versendet, wenn der Lieferant es verlangt.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante A: Lieferant kann Gesamtmenge frueher liefern und sagt muendlich zu -> neuen Termin in Bestellung eintragen, keine AB aktiv anfordern.
- Variante B: Lieferant bestaetigt nicht nur muendlich bzw. AB ist zu erwarten -> AB ggf. ueber EK-008 nachhalten.
- Variante C: Lieferant kann nur Teilmenge frueher liefern -> EK-023.
- Ausnahme: Lieferant kann nicht vorziehen -> kein neuer Termin; Rueckmeldung an EK-012, dort Massnahmen ergreifen.
- Ausnahme: Lieferant gibt keine belastbare Zusage -> AB-/Rueckmeldedokumentation bleibt offen.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: Kein konkreter Einzelfall dokumentiert; Grundablauf und Abgrenzung zu EK-023/EK-012 wurden geschaerft.

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Bedarfstermin, bestaetigter Liefertermin, vorgezogener Liefertermin
- Prozessfrequenz: anlassbezogen bei Fehlteilen oder kritischem Bedarf

## Risiken, Probleme, Hinweise
- ERP-kritisch: Der neue Liefertermin und die Lieferantenzusage muessen nachvollziehbar sein.
- ERP-kritisch: Teilmengenpfad EK-023 und Nicht-Machbarkeit EK-012 duerfen nicht mit einfacher Terminpflege vermischt werden.

## Offene Fragen
- Frage 1 (geklaert 2026-06-15): Der zugesagte neue Termin wird in die Bestellung eingetragen.
- Frage 2 (geklaert 2026-06-15): Wenn nur eine Teilmenge frueher moeglich ist, gehoert der Pfad zu EK-023.
- Frage 3 (geklaert 2026-06-15): Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen.
- Frage 4 (geklaert 2026-06-15): Wenn der Lieferant den neuen Termin muendlich zusagt, wird keine AB aktiv angefordert.
- Frage 5 (geklaert 2026-06-15): Termine vorziehen wird von der Einkaeuferin durchgefuehrt.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-15
- Statusbegruendung: Ablauf, Entscheidungslogik, Dokumentation des neuen Termins in der Bestellung, AB-Logik bei muendlicher Zusage und Abgrenzung zu EK-023 und EK-012 sind beschrieben. Bei Nicht-Machbarkeit ist geklaert, dass es keinen neuen Termin gibt und EK-012 Massnahmen ergreifen muss.
- Naechster Vertiefungsschritt: Detailkriterien klaeren, wann Materialbeschaffung als nicht moeglich gilt.
