---
id: EK-008
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: Auftragsbestaetigung pflegen
status: beschrieben
vollstaendigkeit_pct: 97
owner_rolle: Einkaeuferin (Kollegin 3)
letzte_aktualisierung: 2026-06-07
---

# Auftragsbestaetigung pflegen

## Kurzbild
- Zweck / Ergebnis: AB-Nummer und zugesagte Liefertermine werden in Navision erfasst; Abweichungen werden an den Einkaeufer zur Entscheidung gegeben
- In Scope: Eingang der AB per Mail, manuelle Erfassung in Navision, Erkennen von Abweichungen, Information an Einkaeufer
- Out of Scope: Anmahnung fehlender AB (EK-009), Lieferueberwachung (EK-010)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Procure2Stock, Make2Stock, ETO
- Vorprozess(e): EK-006 Bestellung erzeugen und ausloesen
- Folgeprozess(e): EK-009 AB-Anmahnungen, EK-010 Lieferanmahnungen, EK-012 Fehlteileliste; bei Mengen-/Preisabweichung ggf. EK-024 Stornierung oder EK-025 Mengenerhoehung oder EK-006 Neubestellung
- Trigger: Auftragsbestaetigung des Lieferanten geht per Mail ein

## Input
- Input 1: AB-Mail des Lieferanten mit AB-Nummer, Liefertermin, Menge, Preis
- Input 2: Offene Bestellung in Navision

## Output
- Output 1: AB-Nummer auf der Bestellung in Navision eingetragen
- Output 2: Zugesagter Liefertermin auf der Bestellung erfasst
- Output 3: Bei betroffener Reservierung wird bei Fertigungsauftraegen der Produktionsleiter oder bei Verkaufsauftraegen der Projektleiter informiert; zusaetzlich wird der Einkaeufer informiert.
- Output 4: Bei Preis-, Mengen- oder Terminabweichung ohne betroffene Reservierung ist der Einkaeufer informiert und entscheidet ueber weitere Behandlung.
- Output 5: Nach Entscheidung wird die Bestellung angepasst oder storniert
- Output 6: Ggf. wird eine Klaerung mit dem Lieferanten ausgeloest
- Output 7: Storno / Bestellanpassung wird durch den verantwortlichen Einkaeufer in Navision umgesetzt
- Output 8: Entscheidung ist nicht separat dokumentiert; sichtbar ist die geaenderte Bestellung / Stornierung

## Rollen
- Hauptrolle / Owner: Einkaeuferin (Kollegin 3)
- Beteiligte Rollen: verantwortlicher Einkaeufer, ggf. Produktionsleiter, ggf. Projektleiter
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision Bestellformular, E-Mail
- Wichtige Datenobjekte / Felder: AB-Nummer, zugesagter Liefertermin, Menge, Preis, Reservierung
- Relevante Stammdaten: Lieferant, Bestellung, Artikel

## Wesentliche Schritte
1. AB-Mail geht ein und wird geoeffnet.
2. AB-Nummer und Liefertermin werden manuell in Navision eingetragen.
3. Abgleich: Weicht AB von Bestellung ab?
4. Bei Preis-, Mengen- oder Terminabweichung wird geprueft, ob eine Reservierung betroffen ist.
5. Wenn eine Reservierung betroffen ist, wird bei Fertigungsauftraegen der Produktionsleiter oder bei Verkaufsauftraegen der Projektleiter informiert; zusaetzlich wird der Einkaeufer informiert.
6. Wenn keine Reservierung betroffen ist, wird bei Preis-, Mengen- oder Terminabweichung der Einkaeufer informiert.
7. Einkaeufer entscheidet ueber die weitere Behandlung.
8. Einkaeufer entscheidet, ob storniert wird oder ob die Bestellung angepasst wird.
9. Einkaeufer entscheidet auch, ob mit dem Lieferanten gesprochen / geklaert wird.
10. Der verantwortliche Einkaeufer fuehrt Storno oder Bestellanpassung in Navision aus.
11. Der verantwortliche Einkaeufer klaert bei Bedarf mit dem Lieferanten.

## Entscheidungen und Regeln
- Entscheidung bei Abweichung: Einkaeufer wird informiert und entscheidet frei ueber die weitere Behandlung.
- Folgeentscheidung: Einkaeufer entscheidet, ob die Bestellung storniert oder angepasst wird.
- Folgeentscheidung: Einkaeufer entscheidet auch, ob mit dem Lieferanten gesprochen / geklaert wird.
- Umsetzungsregel: Der verantwortliche Einkaeufer fuehrt Storno oder Bestellanpassung in Navision aus.
- Umsetzungsregel: Der verantwortliche Einkaeufer klaert bei Bedarf mit dem Lieferanten.
- Dokumentationsregel: Die Entscheidung wird nicht separat dokumentiert; sichtbar ist nur die Aenderung der Bestellung bzw. die Stornierung.
- Abweichungsregel: Bei Preis-, Mengen- oder Terminabweichung wird zuerst geprueft, ob eine Reservierung betroffen ist.
- Reservierungsregel: Wenn eine Reservierung betroffen ist, wird bei Fertigungsauftraegen der Produktionsleiter oder bei Verkaufsauftraegen der Projektleiter informiert; zusaetzlich wird immer der Einkaeufer informiert.
- Informationsregel: Wenn Preis, Menge oder Termin abweicht, ohne dass eine Reservierung betroffen ist, wird der Einkaeufer informiert.
- Regelverweis: Detailregeln zur Akzeptanz / Ablehnung von Preis-, Mengen- oder Terminabweichungen gehoeren spaeter in die Regeldatenbank.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante 1: Abweichung ohne Reservierungsbetroffenheit -> Einkaeufer wird informiert und entscheidet
- Variante 2: Abweichung mit Reservierungsbetroffenheit bei Fertigungsauftrag -> Produktionsleiter und Einkaeufer werden informiert
- Variante 3: Abweichung mit Reservierungsbetroffenheit bei Verkaufsauftrag -> Projektleiter und Einkaeufer werden informiert
- Variante 4: Entscheidung fuehrt zu Storno
- Variante 5: Entscheidung fuehrt zu Anpassung der Bestellung
- Variante 6: Entscheidung fuehrt zu Klaerung mit Lieferant
- Medienbruch: AB kommt per Mail, wird manuell in Navision uebertragen

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch? AB per Mail, manuelle Pflege in Navision
- Was war besonders? Abweichungen werden an den Einkaeufer zur Entscheidung gegeben

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: offene AB, fehlende Liefertermine
- Fristen / SLA / Zielwerte: noch offen
- Prozessfrequenz: laufend nach AB-Eingang

## Risiken, Probleme, Hinweise
- Pain Points: AB-Abweichungen erzeugen manuelle Entscheidung
- bekannte Qualitaetsprobleme: noch offen
- Vermutete Luecken in der Beschreibung: konkretes Beispiel fuer Validierung

## Offene Fragen
- Frage 1 (geklaert 2026-05-14): Kollegin 3 hebt Reservierung auf und informiert Betroffene.
- Frage 2 (geklaert 2026-05-14): Navision zeigt direkt an, welche Reservierung einen Konflikt verursacht.
- Frage 3 (teilweise geklaert 2026-06-07): Bei AB-Abweichung wird der Einkaeufer informiert und entscheidet.
- Frage 4 (geklaert 2026-06-08): Der Einkaeufer ist vollkommen frei und entscheidet.
- Frage 5 (teilweise geklaert 2026-06-08): Einkaeufer entscheidet, ob storniert wird oder die Bestellung angepasst wird.
- Frage 6 (teilweise geklaert 2026-06-08): Einkaeufer entscheidet auch, ob mit dem Lieferanten geredet wird.
- Frage 7 (geklaert 2026-06-08): Verantwortlicher Einkaeufer fuehrt Storno oder Bestellanpassung in Navision aus.
- Frage 8 (geklaert 2026-06-08): Verantwortlicher Einkaeufer kontaktiert den Lieferanten bei Klaerungsbedarf.
- Frage 9 (geklaert 2026-06-08): Keine separate Dokumentation ausser Aenderung der Bestellung / Stornierung.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-07
- Statusbegruendung: Eingang und Pflege der AB beschrieben; bei Abweichung wird der Einkaeufer informiert und entscheidet frei; Folgehandlung ist Storno, Bestellanpassung oder Klaerung mit Lieferant; Umsetzung in Navision und Lieferantenkontakt liegen beim verantwortlichen Einkaeufer; keine separate Entscheidungsdokumentation ausser Aenderung der Bestellung / Stornierung
- Naechster Vertiefungsschritt: Konkretes Beispiel fuer Validierung aufnehmen
