---
id: EK-027
abteilung: Einkauf
ebene: L3
cluster: EOL & Abkündigung
prozessname: LTB-Bestellung und Artikelsperrung
status: beschrieben
vollstaendigkeit_pct: 78
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-06-08
---

# LTB-Bestellung und Artikelsperrung

## Kurzbild
- Zweck / Ergebnis: Nach GL-Freigabe wird die LTB-Bestellung ausgelöst, anschließend der Artikel mit Einkaufssperre und Sicherheitsbestand versehen, damit kein Nachschub mehr ausgelöst wird und der LTB-Bestand rechtzeitig erkannt wird wenn er knapp wird
- In Scope: LTB-Bestellung, Einkaufssperre, Sicherheitsbestand
- Out of Scope: Entscheidung über LTB-Menge (→ EK-026)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: EOL & Abkündigung
- E2E-Kontext: LTB
- Vorprozess(e): EK-026 LTB-Entscheidung koordinieren (inkl. GL-Freigabe)
- Folgeprozess(e): Wareneingangsprozess (Lager), Bestandsüberwachung über Sicherheitsbestand
- Trigger: GL-Freigabe der LTB-Menge liegt vor

## Input
- Input 3: Genehmigte LTB-Menge bzw. GL-genehmigte Entscheidung per Mail
- Input 1: Freigegebene LTB-Menge
- Input 2: Lieferant und Hersteller aus Hersteller-Lieferantenmatrix (EK-014)

## Output
- Output 4: Einkauf bestellt nach GL-genehmigter LTB-Entscheidung
- Output 1: LTB-Bestellung in Navision angelegt und versendet
- Output 2: Einkaufssperre auf dem Artikel gesetzt (kein weiterer Nachschub wird durch Bestellvorschlag ausgelöst)
- Output 3: Sicherheitsbestand definiert (Alarmschwelle für rechtzeitige Reaktion wenn LTB nicht ausreicht)

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Einkaufsleiter (ggf. Freigabe bei Betrag > 50.000 €)

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Bestellung, Artikelstamm, Sicherheitsbestand, Einkaufssperre)
- Wichtige Datenobjekte / Felder: Einkaufssperre-Flag, Sicherheitsbestand, Bestellmenge, Bestelldatum

## Wesentliche Schritte
0. Einkauf erhaelt die GL-genehmigte LTB-Menge bzw. Entscheidung in der Regel per Mail.
0. Einkauf bestellt anschliessend.
1. Einkäufer legt LTB-Bestellung in Navision an (normale Bestellmaske)
2. Bestellung wird an Lieferant versendet (per Mail-Routine)
3. Einkaufssperre auf dem Artikel gesetzt → Artikel erscheint nicht mehr im Bestellvorschlag
4. Sicherheitsbestand definiert → bei Unterschreitung wird Alarm / Vorschlag ausgelöst

## Entscheidungen und Regeln
- Sicherheitsbestand: Höhe wird vom Einkauf / Einkaufsleiter festgelegt (Erfahrungswert, kein festes Schema)
- Bei Bestellwert > 50.000 € zusätzliche GL-Freigabe erforderlich (bereits durch EK-026 abgedeckt)

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: LTB-Bestellung nicht vollständig lieferbar → ggf. erneute Entscheidung über Alternativartikel
- Ausnahme: Sicherheitsbestand wird unterschritten bevor neuer Artikel freigegeben ist → Notfallbeschaffung

## Offene Fragen
- Nach welchem Schema wird der Sicherheitsbestand berechnet?
- Wird die Einkaufssperre in Navision dokumentiert / kommentiert, damit der Kontext nicht verloren geht?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf vollständig beschrieben; Detailregeln zu Sicherheitsbestand offen
