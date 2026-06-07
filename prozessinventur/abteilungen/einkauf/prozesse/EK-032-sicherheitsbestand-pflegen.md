---
id: EK-032
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Sicherheitsbestand pflegen und prüfen
status: kandidat
vollstaendigkeit_pct: 40
owner_rolle: Einkäufer / Einkaufsleiter
letzte_aktualisierung: 2026-05-14
---

# Sicherheitsbestand pflegen und prüfen

## Kurzbild
- Zweck / Ergebnis: Sicherheitsbestand am Artikel in Navision wird reaktiv gesetzt oder angepasst, wenn Lieferzeiten oder Versorgungsrisiken das erfordern; periodisch auf Sinnhaftigkeit geprüft
- In Scope: Eintrag und Anpassung des Sicherheitsbestands am Artikel
- Out of Scope: MOQ/VPE (stehen in den Preiszeilen, nicht am Artikel)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): Erkenntnis aus Lieferantenbeobachtung (EK-010, EK-019) oder Fehlteile-Meeting (EK-012)
- Folgeprozess(e): EK-001 (Bestellvorschlag verwendet Sicherheitsbestand als Parameter)
- Trigger A (reaktiv): Einkäufer bemerkt hohe Lieferzeiten oder Versorgungsrisiko bei einem Artikel
- Trigger B (periodisch): Alle paar Monate — alle bestehenden Sicherheitsbestände werden vollständig geprüft (nicht nur zuletzt geänderte)

## Input
- Input 1: Beobachtung aus dem Tagesgeschäft (z. B. Lieferzeit gestiegen, Engpass)
- Input 2: Bestehende Sicherheitsbestandswerte am Artikel in Navision
- Input 3: Verbrauchshistorik

## Output
- Output 1: Aktualisierter Sicherheitsbestandswert am Artikel in Navision
- Output 2: Ggf. Löschung nicht mehr sinnvoller Sicherheitsbestände

## Rollen
- Hauptrolle / Owner: Einkäufer (Eintrag) — Einkaufsleiter (Prüfung)?
- Beteiligte Rollen: noch unklar
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Artikelstamm
- Wichtige Datenobjekte / Felder: Sicherheitsbestand am Artikel
- Relevante Stammdaten: Artikel, Verbrauchshistorik

## Wesentliche Schritte
1. (Reaktiv) Erkenntnis, dass Sicherheitsbestand notwendig oder anzupassen ist
2. Artikel aufrufen in Navision
3. Sicherheitsbestandswert eintragen oder ändern
4. (Periodisch) Alle bestehenden Sicherheitsbestände sichten und auf Sinnhaftigkeit prüfen
5. Nicht mehr sinnvolle Werte entfernen oder anpassen

## Entscheidungen und Regeln
- Entscheidung: Wie hoch wird der Sicherheitsbestand gesetzt? (Faustformel? Lieferzeit × Durchschnittsverbrauch?)
- Entscheidung: Wer entscheidet — Einkäufer allein oder Einkaufsleiter?
- Rhythmus periodische Prüfung: "alle paar Monate" — konkreter Rhythmus unklar

## Varianten, Ausnahmen und Fehlerfälle
- Offen: Was passiert, wenn ein Sicherheitsbestand zu hoch gesetzt ist und Überbestand entsteht?
- Offen: Gibt es Artikel, die prinzipiell keinen Sicherheitsbestand haben dürfen (z. B. Auslaufartikel)?

## Offene Fragen
- Frage 1: Wer entscheidet über die Höhe — Einkäufer selbst oder Rücksprache mit Einkaufsleiter?
- Frage 2: Gibt es eine Formel oder Faustformel für die Höhe (z. B. Lieferzeit × Verbrauch)?
- Frage 3: Wie läuft die periodische Prüfung konkret ab — wer macht sie, anhand welcher Liste?
- Frage 4: Gibt es außer Sicherheitsbestand weitere Dispositionsparameter am Artikel (Mindestbestand, Wiederbeschaffungszeit, Losgröße)?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-14
- Statusbegründung: Existenz und Trigger bestätigt, Detaillogik offen
- Nächster Vertiefungsschritt: Entscheidungslogik Höhe, Rhythmus der Prüfung, weitere Dispoparameter klären
