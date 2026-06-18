---
regeldatei_fuer_prozess: EK-006
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-006 - Bestellung erzeugen und ausloesen

## Hinweis
Diese Regeldatei enthaelt das Mindestniveau fuer BPMN-Entscheidungen.
Die detaillierte Regeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate auf Basis der bestaetigten Inventur
- Naechste beste Frage: Konkretes Beispiel fuer eine Bestellung mit oder ohne GL-Freigabe aufnehmen.
- Offene Muss-Fragen: keine fuer BPMN-Mindestniveau

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-006-001 | t1 | Lieferant und Menge sind festgelegt | Bestellgrundlage wird mit Preis, Liefertermin und relevanten Konditionsdaten geprueft | EK-005-Entscheidung, Preisdatenbank, Lieferantenstamm | Einkaeufer | Bestellung kann angelegt werden | Daten fehlen oder fallen als pflegebeduerftig auf | offen | vorlaeufig |
| REG-EK-006-002 | gw1, t2 | Bestellung soll erzeugt werden | Einkaeufer entscheidet, ob aus Bestellvorschlag erzeugt oder manuell angelegt wird | Bestellvorschlag, Bedarf, Lieferant, Menge | Einkaeufer | Erzeugungsweg ist festgelegt | Grund fuer haeufige manuelle Anlage bleibt vertiefungsrelevant | offen | vorlaeufig |
| REG-EK-006-003 | t3 | Erzeugung aus Bestellvorschlag | Positionen werden nach Lieferant gefiltert und aus dem Bestellvorschlag erzeugt | Bestellvorschlag, Lieferant, Menge | Einkaeufer | Bestellung in Navision angelegt | keine | offen | vorlaeufig |
| REG-EK-006-004 | t4 | Manuelle Anlage | Bestellung wird direkt in Navision angelegt | Lieferant, Artikel, Menge, Preis, Termin | Einkaeufer | Bestellung in Navision angelegt | manuelle Anlage ist in der Praxis haeufig | offen | vorlaeufig |
| REG-EK-006-005 | gw2, t5 | Bestellmenge soll nicht in einem Termin geliefert werden | Einkaeufer kann Menge auf mehrere Liefertermine aufteilen | Bestellmenge, Lieferterminbedarf | Einkaeufer | Bestellung enthaelt mehrere Liefertermine | Detailregeln spaeter | offen | vorlaeufig |
| REG-EK-006-006 | gw3, t6, t6a | Konditionsdaten fehlen oder fallen auf | Einkauf beobachtet Zahlungsbedingungen, Lieferbedingungen, Frachtkosten und Mindestbestellwert und pflegt bei Bedarf nach | Lieferantenstamm, Bestellung | Einkaeufer | Konditionsdaten sind geprueft oder nachgepflegt | Schnittstelle zu EK-022 Lieferantenstamm | offen | vorlaeufig |
| REG-EK-006-007 | gw4, t7, gw5 | Bestellwert ca. 50.000 EUR oder Einzelfall | GL-Freigabe wird per Mail oder Unterschrift eingeholt; kein Navision-Systemeintrag | Bestellwert, Einzelfallentscheidung | Einkaufsleiter / Geschaeftsleitung | Bestellung darf versendet werden oder wartet | Freigabe steht aus -> Versand verzoegert | offen | vorlaeufig |
| REG-EK-006-008 | t8 | Bestellung ist angelegt und ggf. freigegeben | Custom-Mailroutine versendet eine oder mehrere Bestellungen an Lieferanten | Bestellung, Lieferanten-Mailadresse | Systemroutine / Einkaeufer | Bestellung ist versendet | Versandfehler nicht vertieft | offen | vorlaeufig |
| REG-EK-006-009 | var4 | Elektronik oder Brokerfall | Elektronik grundsaetzlich Vertragsdistributor; Broker nur bei hohen Lieferzeiten oder Lieferproblemen, Schnittstelle zu EK-033 | Artikelart, Lieferproblem, Brokerentscheidung | Einkaeufer / Entwicklung | Bestellung bleibt fachlich zulaessig | Brokerteile vor Einlagerung Entwicklungspruefung | offen | vorlaeufig |

## Regelinterview-Fragen fuer spaeter
- Wann genau wird eine Bestellung manuell statt aus Bestellvorschlag angelegt?
- Wie wird der Einzelfallentscheid fuer GL-Freigabe unterhalb des Schwellenwerts getroffen?
- Welche Reaktionszeit wird bei GL-Freigabe erwartet?
- Welche Konditionsdaten muessen vor Versand zwingend korrekt sein?
- Welche Versandfehler koennen bei der Custom-Mailroutine auftreten?
