---
id: EK-007
abteilung: Einkauf
ebene: L3
cluster: Bestellung / Freigabe / Auslösung
prozessname: Sonderbestellung durchführen
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: Einkäuferin (Kollegin 3)
letzte_aktualisierung: 2026-05-08
---

# Sonderbestellung durchführen

## Kurzbild
- Zweck / Ergebnis: Beschaffung von Teilen ohne Artikelnummer auf Basis einer genehmigten Bedarfsmeldung
- In Scope: Empfang genehmigter Bedarfsmeldung, manuelle Bestellanlage in Navision
- Out of Scope: Genehmigungsprozess selbst (läuft in CWA), Wareneingang

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestellung / Freigabe / Auslösung
- E2E-Kontext: Procure2Stock, ETO, Service
- Vorprozess(e): Bedarfsmeldung in CWA erstellen und genehmigen lassen (eigener Prozess, tbd)
- Folgeprozess(e): EK-008 Auftragsbestätigungen pflegen (tbd)
- Trigger: Genehmigte Bedarfsmeldung in CWA → automatische Mailbenachrichtigung mit Link

## Input
- Input 1: Genehmigte Bedarfsmeldung (Link per Mail aus CWA)
- Input 2: Inhalte der Bedarfsmeldung (Beschreibung, Menge, Kostenstelle, Antragsteller)

## Output
- Output 1: Bestellung in Navision angelegt (Nummernserie "Sonderxxxx")
- Output 2: Bestellung an Lieferanten versendet

## Rollen
- Hauptrolle / Owner: Einkäuferin (Kollegin 3 im Einkauf)
- Beteiligte Rollen: Antragsteller (Bedarfsmeldung), Abteilungsleiter (Genehmigung bis 500 €), GL (Genehmigung ab 501 €)
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: CWA (Bedarfsmeldung und Genehmigung), Navision (Bestellanlage)
- Wichtige Datenobjekte / Felder: Bedarfsmeldung-ID, Bestellnummer (Sonderxxxx), Genehmigungsstatus
- Relevante Stammdaten: kein Artikelstamm (da kein Navision-Artikel vorhanden)

## Wesentliche Schritte
1. Antragsteller erstellt Bedarfsmeldung in CWA
2. Genehmigung durch Abteilungsleiter (bis 500 €) oder zusätzlich GL (ab 501 €)
3. Nach Genehmigung: Automatische Mail mit Link an Einkäuferin
4. Einkäuferin öffnet Bedarfsmeldung per Link in CWA
5. Einkäuferin legt Bestellung manuell in Navision an (Nummernserie "Sonderxxxx")
6. Bestellung an Lieferanten versenden

## Entscheidungen und Regeln
- Entscheidung 1: Genehmigungsstufe: Abteilungsleiter allein (≤ 500 €) oder zusätzlich GL (≥ 501 €)
- Regel: Bestellungen ohne Navision-Artikelnummer immer über diesen Prozess
- Medienbruch: Genehmigung in CWA, Bestellung in Navision — keine automatische Übergabe

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Was passiert, wenn der Abteilungsleiter nicht verfügbar ist?
- Ausnahme: Bedarfsmeldung unvollständig oder Lieferant unbekannt?
- Medienbruch: CWA → Navision manuell

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd
- Kurzablauf: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: unregelmäßig, anlassbezogen

## Risiken, Probleme, Hinweise
- Pain Points: Medienbruch CWA → Navision, manuelle Übertragung fehleranfällig
- Vermutete Lücken: Wie wird sichergestellt, dass alle genehmigten Bedarfsmeldungen auch bestellt werden?

## Offene Fragen
- Frage 1: Wird die Bestellung nach Anlage auch per Mail-Routine versendet oder anders?
- Frage 2: Wie ist CWA mit Navision verbunden — gibt es einen Datenaustausch oder ist es komplett manuell?
- Frage 3: Gibt es eine Nachverfolgung (AB, Liefertermin) auch für Sonderbestellungen?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Ablauf beschrieben, Schnittstelle CWA/Navision und Nachverfolgung noch offen
- Nächster Vertiefungsschritt: Versandweg und AB-Verfolgung für Sonderbestellungen klären
