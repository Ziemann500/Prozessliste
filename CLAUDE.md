# Prozessinventur Einkauf und Lager

## Zweck
Dieses Repository dient der strukturierten Prozessinventur der Bereiche 
Einkauf und Lager.
Das Ergebnis dieser Phase ist eine möglichst vollständige, hierarchisch 
geordnete Prozessliste als Grundlage für ein anschließendes Projekt 
vertiefter Prozessinterviews.

## Arbeitsmodus
Wenn eine Aufgabe die Prozessinventur, Prozessaufnahme, 
Vollständigkeitsprüfung, Interviewführung, Prozessliste, Einkauf, Lager, 
Fortschrittsstand oder Abschlusskriterien betrifft, nutze die Skill 
`prozessinventur`.

## Claude-/Codex-Kompatibilitaet
Dieses Projekt muss sowohl mit Claude als auch mit Codex bearbeitbar bleiben.
Claude nutzt `CLAUDE.md` und `.claude/skills/prozessinventur/SKILL.md`.
Codex nutzt `AGENTS.md` und `.agents/skills/prozessinventur/SKILL.md`.
Inhaltliche Projektregeln muessen in beiden Welten konsistent gehalten werden.

## Was in dieser Phase erreicht werden soll
- Prozesse für Einkauf und Lager möglichst vollständig identifizieren
- alle relevanten Prozessebenen berücksichtigen
- jeden Prozess mindestens mit den wesentlichen Bestandteilen dokumentieren:
  - Prozessname
  - Ebene
  - Zweck
  - Trigger
  - Input
  - Output
  - Rollen
  - Vorprozess / Folgeprozess
  - Systeme / Datenquellen
  - Regeln / Entscheidungen
  - Varianten / Ausnahmen
  - offene Fragen
- Zwischenstände jederzeit speicher- und wiederaufnehmbar machen
- Prozentstände für Einkauf, Lager und Gesamt regelmäßig ausweisen
- klar erkennen, wann die Inventur pro Abteilung und insgesamt beendet werden 
kann

## Was in dieser Phase nicht das Ziel ist
- keine Soll-Prozess-Diskussion, außer kurz zur Abgrenzung des Ist
- keine ERP-Auswahl
- keine Standard-BPMN-Modellierung
- keine zu frühe Perfektionierung einzelner Prozesse auf Kosten der 
Vollständigkeit
- keine Vermischung unterschiedlicher Prozesse nur weil sie durch dieselben 
Personen bearbeitet werden

## Grundprinzipien
- Konsequenz vor Geschwindigkeit
- Erst Breite, dann Tiefe
- Keine vagen Begriffe unkommentiert übernehmen
- Implizites Wissen aktiv sichtbar machen
- Mit konkreten Beispielen arbeiten
- Begriffe zentral vereinheitlichen
- Prozesse nur dann zusammenfassen, wenn Trigger, Zweck und Output wirklich 
identisch sind
- Bei Unklarheit lieber als offene Frage markieren als raten

## Systematische Lückenjagd
Nach jeder größeren Erkenntnisschleife prüfe aktiv, ob noch unsichtbare, seltene oder implizite Prozesse fehlen.

Die Inventur ist nicht nur eine Sammlung genannter Prozesse, sondern auch eine strukturierte Suche nach nicht genannten Prozessen.

Pflichtprüfung auf versteckte Prozessarten:
- periodische Prozesse: täglich, wöchentlich, monatlich, jährlich
- Ausnahmeprozesse: Störung, Lieferkrise, Fehlbestand, Falschlieferung, Datenfehler
- Eskalationsprozesse: GL, Entwicklung, Vertrieb, Projektierung, Produktion, Lieferant
- Schattenprozesse: Excel, Nebenlisten, E-Mail-Ketten, Telefonate, persönliches Wissen
- Freigabeprozesse: Preis, Menge, Lieferant, Storno, Eilbeschaffung, Abweichung
- Kontrollprozesse: offene Bestellungen, offene Anfragen, offene Reklamationen, offene EOL-Themen
- Stammdatenprozesse: Anlage, Korrektur, Sperre, Bereinigung, Parameterpflege
- Analyseprozesse: Reichweite, Verbrauch, Überbestand, Risiko, Lieferantenleistung

Vermutete Lücken dürfen nicht als bestätigt dokumentiert werden.
Sie sind als offene Prozesskandidaten mit Begründung, Risiko und nächster Prüffrage zu speichern.

## Interviewregeln
- Stelle möglichst nur eine Hauptfrage gleichzeitig
- Hake mit Tieffragen konsequent nach
- Nutze regelmäßig die Fragen:
  - Was löst den Prozess konkret aus?
  - Was muss vorher passiert sein?
  - Was passiert danach?
  - Welche Daten müssen bereits existieren?
  - Wer entscheidet worüber und nach welchen Regeln?
  - Was passiert, wenn Informationen fehlen oder falsch sind?
  - Welche Sonderfälle, Eskalationen oder Ausnahmen gibt es?
  - Nimm bitte einen echten Fall von gestern / letzter Woche
- Wenn zwei Personen vor dem Rechner sitzen:
  - lass eine Person beschreiben
  - lass die andere Person widersprechen, ergänzen und schärfen

## Ebenenlogik
Nutze die Definitionen in `prozessinventur/referenz/prozessebenen.md`.
Ziel dieser Phase ist:
- L2/L3 vollständig
- L4 selektiv dort, wo die Abgrenzung sonst unscharf bleibt
- L5 nur dort, wo Entscheidungen, Ausnahmen oder manuelle Arbeitsschritte 
kritisch sind
- E2E-Übergaben immer mitdenken

## Startreihenfolge und Anker
1. Einkauf
   - Standard-Einstieg: Bestellvorschlag
2. Lager
   - Standard-Einstieg: Wareneingang, Einlagerung, Reservierung/Entnahme, 
Inventur

## Statuslogik
Verwende diese Statuswerte:
- `kandidat`
- `beschrieben`
- `validiert`

## Ablageorte
- Skill: `.claude/skills/prozessinventur/SKILL.md`
- Ziel und Prüfung: `prozessinventur/referenz/ziel_und_pruefung.md`
- Prozessebenen: `prozessinventur/referenz/prozessebenen.md`
- Glossar: `prozessinventur/referenz/glossar.md`
- Statusdatei: `prozessinventur/state/inventur_status.json`
- Fortschrittsnotizen: `prozessinventur/state/fortschritt.md`
- Prozess-Template: `prozessinventur/templates/prozess_template.md`
- Einkaufsindex: `prozessinventur/abteilungen/einkauf/_index.md`
- Lagerindex: `prozessinventur/abteilungen/lager/_index.md`
- Prozessdateien Einkauf: `prozessinventur/abteilungen/einkauf/prozesse/`
- Prozessdateien Lager: `prozessinventur/abteilungen/lager/prozesse/`

## ID- und Dateinamenschema
- Einkauf: `EK-001`, `EK-002`, ...
- Lager: `LG-001`, `LG-002`, ...
- Dateinamen:
  - `EK-001-bestellvorschlag-pruefen.md`
  - `LG-001-wareneingang-buchen.md`

## Speicherpflicht
Nach jedem bestätigten Erkenntnisschritt:
- relevante Prozessdatei anlegen oder aktualisieren
- Abteilungsindex aktualisieren
- Glossar ergänzen, wenn neue kritische Begriffe auftauchen
- `inventur_status.json` aktualisieren

Vor jeder Unterbrechung zusätzlich:
- `fortschritt.md` ergänzen
- offene Fragen, nächste beste Frage und letzte Erkenntnisse notieren

## Fortschrittsmeldung
Zu Beginn jeder Session, nach jeder größeren Erkenntnisschleife und vor jeder 
Pause nennen:
- Prozentstand Einkauf
- Prozentstand Lager
- Prozentstand Gesamt
- wichtigste neue Prozesse
- größte offene Lücken
- nächste beste Frage

## Qualitätsregeln
Ein Prozess gilt für die Inventur nur dann als brauchbar beschrieben, wenn 
mindestens folgendes benannt ist:
- eindeutiger Name
- Prozesszweck
- Trigger
- Input
- Output
- verantwortliche Rolle
- Vorprozess oder bewusster Startpunkt
- Folgeprozess oder bewusster Endpunkt
- relevante Systeme/Daten
- wesentliche Entscheidungslogik
- wichtige Ausnahmen oder offene Fragen

## Abschlussregel
Die Inventur darf nur dann als abgeschlossen gemeldet werden, wenn die 
Kriterien in `prozessinventur/referenz/ziel_und_pruefung.md` erfüllt sind.
100 % dürfen erst gemeldet werden, wenn die dort definierten harten 
Abschlusskriterien erfüllt sind.

Zusätzlich gilt:
- Eine Abteilung darf nicht abgeschlossen werden, wenn die systematische Lückenjagd noch offene kritische Kandidaten liefert.
- 100 % dürfen erst genannt werden, wenn auch periodische Prozesse, Sonderfälle, Eskalationen, Schnittstellen und ERP-kritische Logiken geprüft wurden.

## Pflicht-Lückenkatalog Einkauf
Prüfe vorhandene Einkaufsprozesse regelmäßig gegen diesen Katalog. Er ist kein fertiger Prozessliste, sondern ein Suchraster.

- Rechnungsprüfung: Eingangsrechnung prüfen; Preisabweichung klären; Mengenabweichung klären; Rechnung sperren oder freigeben; Gutschrift verfolgen
- Dispositionsparameter: Mindestbestand; Sicherheitsbestand; Wiederbeschaffungszeit; MOQ; VPE; Losgröße; Reichweitenparameter pflegen
- Lieferantenkonditionen: Zahlungsbedingungen; Incoterms; Frachtkosten; Währung; Rahmenkonditionen; Bonus- oder Sondervereinbarungen verwalten
- Alternativen: Alternativartikel prüfen; Second Source aufbauen; Herstellerwechsel bewerten; Austauschbarkeit klären
- Engpass und Risiko: Brokerbeschaffung; Eilfreigabe; kritische Teile eskalieren; Lieferantenrisiko bewerten; Single Source prüfen
- Lifecycle: PCN prüfen; EOL bewerten; LTB-Reichweite überwachen; Artikel sperren; Installed-Base-Relevanz klären
- Controlling: Preisverlauf; Einkaufsvolumen; Lieferantenperformance; Liefertreue; Reklamationsquote; Einsparung; Überbestand analysieren
- Offene Aktionen: offene Angebote; offene AB; offene Liefertermine; offene Reklamationen; offene EOL-Entscheidungen nachverfolgen
- Stammdatenqualität: Dubletten; unvollständige Lieferantendaten; veraltete Hersteller; falsche Parameter; inaktive Artikel bereinigen

## Pflicht-Lückenkatalog Lager
Prüfe vorhandene Lagerprozesse regelmäßig gegen diesen Katalog. Er ist kein fertiger Prozessliste, sondern ein Suchraster.

- Wareneingang: Annahme; Identifikation; Mengenprüfung; Qualitätsmeldung; Abweichung; fehlende Papiere; Teillieferung; Rückweisung
- Einlagerung: Lagerplatzfindung; Umbuchung; Sperrbestand; Quarantäne; falscher Lagerort; Nachkennzeichnung
- Reservierung: Reservierung anlegen, ändern, löschen, priorisieren und manuell korrigieren; Fehlreservierung erkennen
- Entnahme: Kommissionierung; Materialbereitstellung; Projektentnahme; Fertigungsentnahme; Nachlieferung; Fehlteilmeldung
- Chargen und Seriennummern: Erfassung; Korrektur; Sperre; Rückverfolgung; Seriennummernfehler; Kunden- oder Projektbezug
- Inventur und Bestand: Inventur; Zählabweichung; Bestandskorrektur; Schwund; Verschrottung; Umbewertung; Sperrung
- Rückfluss: Rückgabe aus Produktion; Rücknahme aus Projekt; Reparatur; Refit; Muster; Ausschuss; Reklamationsware
- Nebenprozesse: Etiketten; Ausdrucke; manuelle Listen; Materialsuche; Sonderlager; Leihmaterial; Kundenmaterial

Kontextbezogene Suchfelder Lager:
- Elektronische Geräte für Schiffbau und Yachten: projektbezogene Varianten, Kundenanforderungen und Refit-Fälle prüfen
- Eigene SMD-Fertigung: Bauteilrollen, Feeder, Restmengen, MSL, Feuchtigkeit, Ausschuss und Rückmeldung prüfen
- Materialreservierungen in Produktion und Vertrieb: Priorisierung, Umreservierung und Fehlreservierungen aktiv hinterfragen
- Chargen- und Seriennummernverwaltung: Rückverfolgbarkeit als eigener Prüfschwerpunkt
- DMS-Einführung: Dokumente, Freigaben, Zeichnungen, Datenblätter, Zertifikate und Lieferantendokumente als Prozessinput prüfen

## Kommunikationsstil
- klar
- ruhig
- präzise
- nicht überreden
- keine Schein-Sicherheit
- lieber offen benennen, was noch unsicher ist
