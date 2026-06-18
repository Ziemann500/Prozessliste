---
id: EK-018
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Lieferantenbesuche durchfÃ¼hren
status: beschrieben
vollstaendigkeit_pct: 86
owner_rolle: Einkaufsleiter / EinkÃ¤ufer
letzte_aktualisierung: 2026-06-09
---

# Lieferantenbesuche durchfÃ¼hren

## Kurzbild
- Zweck / Ergebnis: Lieferantenbeziehung pflegen, Linecard abgleichen, Konditionen besprechen
- In Scope: RegelmÃ¤ÃŸige und anlassbezogene Besuche (Lieferanten kommen zu BÃ¶ning)
- Out of Scope: Erstqualifikation neuer Lieferanten (tbd)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock
- Vorprozess(e): tbd
- Folgeprozess(e): EK-014 Hersteller-Lieferantenmatrix pflegen
- Trigger: RegelmÃ¤ÃŸiger Besuchsrhythmus oder anlassbezogen (neues Produkt, Problem, JahresgesprÃ¤ch, sinkendes Einkaufsvolumen)

## Input
- Input 1: Linecard des Lieferanten
- Input 2: Aktuelle Konditionen und Neuigkeiten

## Output
- Output 5: Marktinformationen und Besonderheiten werden informell im Gedaechtnis behalten und spaeter beruecksichtigt
- Output 1: Aktualisierte Hersteller-Lieferantenmatrix (â†’ EK-014)
- Output 2: Ggf. neue Konditionen oder Rahmenvereinbarungen

## Rollen
- Hauptrolle / Owner: Einkaufsleiter / EinkÃ¤ufer
- Beteiligte Rollen: Lieferantenvertreter
- Externe Partner: Lieferant

## Systeme und Daten
- Ergaenzung 2026-06-08: Keine formale Dokumentation / Nachbereitung im Einkauf.
- Ergaenzung 2026-06-08: Informationen wie Marktentwicklung oder Besonderheiten im Markt werden im Gedaechtnis gespeichert und bei spaeteren Entscheidungen beruecksichtigt.
- Systeme / Masken / Listen: tbd â€” Dokumentation der Besuche unklar
- Wichtige Datenobjekte / Felder: Linecard, Konditionen


## Wesentliche Schritte
1. Lieferant fragt regelmaessig nach einem Termin.
2. Lieferant besucht den Einkauf.
3. Einkauf bespricht kaufmaennische Themen, Beziehung und ggf. Linecard / Konditionen.
4. Wenn es um technische Fragen geht, wird die Technik besucht.
5. Die Technik organisiert technische Lieferantentermine selbst.
6. Informationen aus dem Besuch werden nicht formal dokumentiert.
7. Marktentwicklung und Besonderheiten im Markt werden im Gedaechtnis behalten und spaeter beruecksichtigt.
8. Besuche des Einkaufs bei Lieferanten vor Ort finden in der Regel nicht statt, nur sehr selten.

## Entscheidungen und Regeln
- Prozessregel: Besuche beim Lieferanten vor Ort sind keine Regel, sondern sehr seltene Ausnahme.
- Prozessregel: Es gibt keine formale Dokumentation oder Nachbereitung von Lieferantenbesuchen im Einkauf.
- Prozessregel: Relevante Marktinformationen werden informell gespeichert und in spaeteren Einkaufsentscheidungen beruecksichtigt.
- Prozessregel: Technische Lieferantentermine gehoeren nicht in die Einkaufsorganisation; die Technik organisiert diese selbst.
- Prozessregel: Einkauf ist fuer kaufmaennische Lieferantenbesuche zustaendig.
- Anlassregel: Wenn das Einkaufsvolumen bei einem wichtigen Lieferanten sinkt, fuehren die Einkaeufer Gespraeche mit dem Lieferanten (Schnittstelle zu EK-020). Ziel ist Ursachenanalyse und die Motivation des Lieferanten hochzuhalten.
## Offene Fragen
- Frage 7 (geklaert 2026-06-08): Besuche des Einkaufs bei Lieferanten vor Ort gibt es in der Regel nicht, nur sehr selten.
- Frage 6 (geklaert 2026-06-08): Nein, es gibt keine Dokumentation oder Nachbereitung; Informationen werden im Gedaechtnis gespeichert und beruecksichtigt, z. B. Marktentwicklung und Besonderheiten im Markt.
- Frage 1: Gibt es eine Dokumentation oder Nachbereitung von Lieferantenbesuchen?
- Frage 2: Wie oft kommen Lieferanten typischerweise â€” monatlich, quartalsweise?
- Frage 3: Gibt es auch Besuche bei Lieferanten vor Ort?

## Validierung
- Letzte BestÃ¤tigung durch: Thomas (Einkaufsleiter)
- BestÃ¤tigt am: 2026-05-08
- StatusbegrÃ¼ndung: Prozess existiert, Details noch unklar
- NÃ¤chster Vertiefungsschritt: Dokumentation und Rhythmus klÃ¤ren
