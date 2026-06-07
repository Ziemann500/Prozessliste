---
id: EK-021
abteilung: Einkauf
ebene: L3
cluster: Bestellung / Freigabe / Auslösung
prozessname: Bestelländerung durchführen
status: beschrieben
vollstaendigkeit_pct: 60
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Bestelländerung durchführen

## Kurzbild
- Zweck / Ergebnis: Eine bereits ausgelöste Bestellung wird nachträglich angepasst (Menge, Termin, Teillieferung)
- In Scope: Änderung in Navision, informelle Lieferanteninformation, neue AB anfordern
- Out of Scope: Erstbestellung (→ EK-006), AB-Erfassung (→ EK-008)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestellung / Freigabe / Auslösung
- E2E-Kontext: Make2Stock, Order2Delivery, ETO
- Vorprozess(e): EK-012 Fehlteile-Meeting (bei Vorziehung/Teillieferung) oder EK-008 AB pflegen (bei Abweichung in AB)
- Folgeprozess(e): EK-008 Auftragsbestätigung pflegen (neue AB einholen)
- Trigger: (1) Fehlteilemanagement → Vorziehung oder Teillieferung vorab; (2) AB des Lieferanten weicht ab (Menge, Preis); (3) Wareneingang zeigt Mengenabweichung → Einkauf entscheidet ob Akzeptanz

## Input
- Input 1: Bestehende Bestellung in Navision
- Input 2: Änderungsbedarf aus Fehlteile-Meeting oder abweichender AB

## Output
- Output 1: Geänderte Bestellung in Navision
- Output 2: Geänderte AB vom Lieferanten (angefordert)
- Output 3: Ggf. erneut versendete Bestellung (nur auf Lieferantenwunsch)

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Lieferant (Gegenbestätigung), ggf. Einkaufsleiter
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellformular; ggf. Mail-Routine
- Wichtige Datenobjekte / Felder: Bestellmenge, Liefertermin, Preis, AB-Nummer

## Wesentliche Schritte
1. Änderungsbedarf identifizieren (aus Fehlteile-Meeting oder abweichender AB)
2. Bestellung in Navision anpassen (Menge, Termin oder Teillieferung)
3. Lieferant informieren (formlos per Mail oder Telefon)
4. Neue/geänderte AB vom Lieferanten anfordern
5. Bestellung nur erneut versenden, wenn Lieferant das ausdrücklich verlangt

## Entscheidungen und Regeln
- Regel: Navision-Bestellung wird immer geändert (Systemwahrheit bleibt aktuell)
- Regel: Erneuter formaler Versand nur auf expliziten Wunsch des Lieferanten
- Manuelle Ermessensentscheidungen: Wie wird der Lieferant informiert (Mail, Telefon)?

## Varianten, Ausnahmen und Fehlerfälle
- Variante A: Vorziehung — Liefertermin wird vorgezogen (Fehlteile)
- Variante B: Teillieferung vorab — Lieferant soll Teil der Menge früher liefern
- Variante C: AB weicht ab — Menge oder Preis stimmt nicht, Klärung erforderlich
- Variante D: Wareneingangsabweichung akzeptiert → Bestellung in Navision anpassen
- Variante D nicht akzeptiert: direkte Kommunikation mit Lieferanten (kein formaler Reklamationsprozess)
- Ausnahme: Lieferant kann Änderung nicht erfüllen → Eskalation (EK-012)

## Offene Fragen
- Frage 1: Gibt es eine Dokumentation der Änderungshistorie auf der Bestellung in Navision?
- Frage 2: Wie wird sichergestellt, dass die neue AB auch tatsächlich eingeht?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf und Trigger klar, Dokumentation und AB-Nachverfolgung offen
- Nächster Vertiefungsschritt: Änderungshistorie in Navision und AB-Kontrolle klären
