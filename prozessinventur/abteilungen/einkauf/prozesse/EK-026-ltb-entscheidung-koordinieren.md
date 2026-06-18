---
id: EK-026
abteilung: Einkauf
ebene: L3
cluster: EOL & Abkündigung
prozessname: LTB-Entscheidung koordinieren
status: beschrieben
vollstaendigkeit_pct: 82
owner_rolle: Entwicklung (Leitung), Einkauf (Koordination)
letzte_aktualisierung: 2026-06-08
---

# LTB-Entscheidung koordinieren

## Kurzbild
- Zweck / Ergebnis: Cross-funktionale Entscheidung über die Handlungsoption bei EOL-Abkündigung (Redesign, Alternativartikel oder LTB) inkl. Mengenfestlegung und GL-Freigabe
- In Scope: Entscheidungsfindung, Mengenfestlegung, GL-Freigabe
- Out of Scope: Erkennung des EOL (→ EK-019), LTB-Bestellung selbst (→ EK-027), Alternativartikel-Freigabe (→ EK-013)

## Einordnung
- Abteilung: Einkauf, Entwicklung, Vertrieb, GL — cross-funktional
- Ebene: L3
- Cluster: EOL & Abkündigung
- E2E-Kontext: LTB, ChangeMgmt, NPI
- Vorprozess(e): EK-019 Einkaufsseitige EOL-Erkennung, oder EOL-Software / PCN-Meldung an Entwicklung
- Folgeprozess(e): EK-027 LTB-Bestellung und Artikelsperrung, oder EK-013 Herstellerartikel freigeben (bei Alternative), oder ChangeMgmt (bei Redesign)
- Trigger: Meldung eines EOL-Artikels durch Einkauf (EK-019) oder Entwicklung (PCN / EOL-Software)

## Input
- Input 1: Betroffene Artikel mit EOL-Information
- Input 2: Bedarfsabschätzung: laufende Fertigungsaufträge, Kundenaufträge, Planung
- Input 3: Optionen von Entwicklung: Alternative verfügbar? Redesign möglich?

## Output
- Output 4: GL-genehmigte LTB-Menge oder genehmigtes Redesign per Mail kommuniziert
- Output 1: Entscheidung: Redesign / Alternativartikel / LTB
- Output 2: LTB-Menge (bei LTB-Entscheid)
- Output 3: Freigabe durch GL (Mengenmeldung mit GL-Unterschrift oder Genehmigung)

## Rollen
- Hauptrolle / Owner: Entwicklung (treibt Optionsprüfung), Einkauf (koordiniert und bereitet LTB-Menge vor)
- Beteiligte Rollen: Vertrieb (Einschätzung Kundenbedarf), Einkaufsleiter, GL (Freigabe)

## Systeme und Daten
- Prozesskommunikation: in der Regel per Mail
- Systeme / Masken / Listen: E-Mail / Meeting, Navision (Bedarfsauswertung)
- Wichtige Datenobjekte / Felder: EOL-Datum, Betroffene Artikelnummern, Stücklisten, geplante Fertigungsmengen

## Wesentliche Schritte
0. Neu hinzugekommene EOL-Teile werden der Entwicklung zur Entscheidung ueber LTB-Menge oder Redesign gegeben.
0. LTB-Menge oder Redesign wird durch die GL genehmigt.
0. Die Kommunikation / Genehmigung erfolgt in der Regel per Mail.
1. Entwicklung prüft Optionen: Alternative (anderer Hersteller), Redesign, oder LTB
2. Bei LTB: Bedarf ermitteln (Entwicklung + Vertrieb + Einkauf gemeinsam)
3. LTB-Menge wird beschlossen
4. GL gibt die Menge und Bestellung frei (Mengenmeldung mit Freigabe)
5. Auftrag an EK-027 oder EK-013 je nach Entscheid

## Entscheidungen und Regeln
- Entscheidung: Entwicklung entscheidet ueber LTB-Menge oder Redesign; GL genehmigt LTB-Menge oder Redesign.
- Entscheidung 1: Welche Option? — liegt bei Entwicklung
- Entscheidung 2: LTB-Menge — Entwicklung + Vertrieb + Einkauf + GL gemeinsam
- GL-Freigabe ist Pflicht vor LTB-Bestellung

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Keine Alternative verfügbar und kein LTB-Angebot mehr vom Hersteller → ungeklärter Fall (tbd)
- Ausnahme: EOL-Datum bereits überschritten → Notfallbeschaffung über Broker (Entwicklungsfreigabe notwendig)

## Offene Fragen
- Gibt es eine feste Eskalationsregel, wenn Entwicklung keine Entscheidung trifft?
- Wie wird die LTB-Menge rechnerisch ermittelt (Formel / Erfahrungswert)?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf und Rollen bekannt; Detailregeln zu Menge und Eskalation offen
