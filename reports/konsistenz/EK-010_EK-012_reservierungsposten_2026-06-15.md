# Konsistenzpruefung EK-010 / EK-012 / MW - Reservierungsposten

Datum: 2026-06-15

## Pruefumfang
- EK-010 Lieferanmahnungen versenden
- EK-012 Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren
- MW-002 Reservierungen manuell verwalten
- MW-003 Naechtliche Reservierungslaeufe
- MW-004 Automatische Reservierungen tagsueber
- Layout-XML der Zeichnungen EK-010 und EK-012

## Prueffragen
- Wird bei FA-/VA-Verschiebung noch faelschlich ein Beleg als Storno-Objekt genannt?
- Verweisen EK-010, EK-012 und MW-Prozesse einheitlich auf Reservierungsposten?
- Sind Storno/Neubestellung, Zusatzbestellung und Verschiebung in EK-010 und EK-012 gleich abgegrenzt?
- Bleiben EK-010 und EK-012 als Zeichnungen fachlich kompatibel?

## Ergebnis
- Kein fachlicher Widerspruch mehr zur Reservierungspostenlogik gefunden.
- EK-010 entscheidet bzw. stoesst die Massnahme an.
- EK-012 beschreibt die Auswirkung im Fehlteilemanagement und den Pfad `Verschiebung versuchen -> Reservierungsposten vorhanden -> Reservierungsposten stornieren -> Verschiebung fortsetzen`.
- MW-002/MW-003/MW-004 beschreiben die Reservierungswirkung: Storno loescht sofort, Neubestellung/Zusatzbestellung koennen wieder reserviert werden, Verschiebung erzwingt vorher Storno des Reservierungspostens.

## Bereinigungen
- EK-012-Inventurquelle von alter Kurzlogik `Eilbestellung / Kundentermin-Verschiebung` auf die bestaetigte Massnahmenlogik gebracht:
  - Storno/Neubestellung
  - Zusatzbestellung
  - FA-Verschiebung
  - VA-Verschiebung
  - Reservierungspostenwirkung
- EK-012-Prozessdefinition begrifflich geglaettet: `Neubestellung oder Zusatzbestellung` statt `Eil-/Zusatzbestellung`.
- EK-012-Beschreibungs-PDF nach der begrifflichen Korrektur neu erzeugt.

## Technische Pruefung
- EK-010 BPMN-MD: validiert
- EK-012 BPMN-MD: validiert
- EK-010 Layout-XML: validiert
- EK-012 Layout-XML: validiert
- EK-010 Optikcheck: 9,6/10, Gate 9,5 bestanden; Resthinweis `large_canvas`
- EK-012 Optikcheck: 10,0/10, Gate 9,5 bestanden

## Resthinweise
- EK-010-Zeichnung bleibt bewusst grob: Sie zeigt die Massnahme FA-/VA-Verschiebung, aber nicht den Reservierungsposten-Unterpfad. Dieser Unterpfad ist in EK-012 sichtbar.
- Detailpflege des Massnahmenstands im Fehlteilemanagement bleibt spaetere Regeldatenbank-/Interviewfrage.
- EK-021 enthaelt weiterhin den Fallback `Eilbestellung anderer Quelle`; das ist nicht als Widerspruch bewertet, weil EK-021 fachlich den Versuch der Terminvorziehung und moegliche Alternativen beschreibt.
