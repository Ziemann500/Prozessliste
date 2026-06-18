---
regeldatei_fuer_prozess: EK-010
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-010-lieferanmahnungen-versenden.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-010 - Lieferanmahnungen versenden

## Hinweis
Diese Regeldatei enthaelt das fuer BPMN sichtbare Mindestniveau. Detailfristen, Versandfehlerbehandlung und Dokumentation des Telefonkontakts bleiben spaetere Regelfragen.

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-010-001 | start, t1 | Woechentlicher Pruefanlass / Arbeitsroutine | Einkaeuferin startet die Lieferanmahnroutine manuell | Kalender / Arbeitsroutine / Navision | Einkaeuferin Lieferanmahnungen | Routine startet | keine automatische Ausfuehrung bestaetigt | offen | bestaetigt |
| REG-EK-010-002 | t2, gw1 | Lieferanmahnroutine laeuft | Navision unterstuetzt beim Finden von Bestellungen mit ueberschrittenem bestaetigtem Liefertermin ohne Wareneingang | offene Bestellungen, bestaetigter Liefertermin, Wareneingangsstatus | Navision / Einkauf | ueberfaellige Bestellungen ja/nein | Selektionskriterien spaeter pruefen | offen | vorlaeufig |
| REG-EK-010-003 | t3 | Ueberfaellige Bestellung vorhanden | Einkauf initiiert das Senden der Lieferanmahnungen; Navision unterstuetzt beim Versand | Bestellung, Lieferant, Mailadresse | Einkaeuferin Lieferanmahnungen / Navision | Lieferant erhaelt Lieferanmahnung | Mailversandfehler offen | offen | vorlaeufig |
| REG-EK-010-004 | gw2, gw3, t4, end_ek008a, end_ek008b | Lieferant nennt neuen Termin | Neuer Liefertermin wird in EK-008 weiterverarbeitet / gepflegt | Rueckmeldung Lieferant, Bestellung | Einkaeuferin Lieferanmahnungen | Folgeprozess EK-008 | Termin unvollstaendig oder unplausibel offen | offen | vorlaeufig |
| REG-EK-010-005 | gw2, t5 | Lieferant antwortet nach Lieferanmahnung nicht | Lieferant erhaelt eine weitere Lieferanmahnung | offene Mahnungen, Bestellung, Lieferant | Einkaeuferin Lieferanmahnungen | weitere Lieferanmahnung versendet | Frist bis zur weiteren Anmahnung offen | offen | bestaetigt |
| REG-EK-010-006 | gw3, t6, end_phone | Lieferant antwortet auch nach weiterer Lieferanmahnung nicht | Letzte Eskalation ist ein Anruf beim Lieferanten | offene Mahnungen, Bestellung, Lieferant, Telefonnummer | Einkaeuferin Lieferanmahnungen | Lieferant wurde angerufen | Frist bis zum Anruf offen | offen | bestaetigt |
| REG-EK-010-007 | gw4, t7 | Artikel ist ueberfaellig | Uebergabe an EK-012 Fehlteileliste / Fehlteile-Meeting | Liefertermin, Bestellung, Wareneingangsstatus, Bedarfsbezug | Einkaeuferin Lieferanmahnungen | Fehlteileprozess angestossen | keine EK-012-Uebergabe allein wegen Fehlteilmeldung oder fehlender Reservierung | offen | bestaetigt |
| REG-EK-010-008 | gw4 | Fehlteil wurde gemeldet oder Reservierung fehlt, Artikel ist aber nicht ueberfaellig | Liefertermin vorziehen versuchen | Fehlteilmeldung, Reservierung, Bestellung, Liefertermin | Einkaeuferin Lieferanmahnungen | Folgeprozess EK-021 als fachliche Abgrenzung | wenn Vorziehen nicht moeglich, weiterer Umgang in EK-021 / EK-012 klaeren | offen | bestaetigt |
| REG-EK-010-009 | t8, gw5 | Uebergabe an EK-012 ist erfolgt | Verantwortlicher Einkaeufer entscheidet analog EK-008 ueber die Massnahme | Fehlteilsituation, Bestellung, Lieferant, Bedarfssituation, Terminlage | Verantwortlicher Einkaeufer | konkrete Massnahme wird ausgewaehlt | Nachverfolgung erfolgt ueber EK-012 Fehlteilemanagement | offen | bestaetigt |
| REG-EK-010-010 | gw5, t9, end_storno | Massnahme Storno / Neubestellung wird entschieden | Einkauf storniert die Bestellung und bestellt woanders neu | Bestellung, Lieferant, Alternativlieferant, Bedarfssituation | Verantwortlicher Einkaeufer | Storno und Ersatzbestellung sind durch Einkauf umgesetzt bzw. angestossen | konkrete Folgeprozesse EK-024 und EK-006 | offen | bestaetigt |
| REG-EK-010-011 | gw5, t10, end_extra | Massnahme Zusatzbestellung wird entschieden | Einkauf bestellt die eventuelle Fehlmenge zusaetzlich | Fehlmenge, Bedarf, Bestellung, Lieferant | Verantwortlicher Einkaeufer | Zusatzbestellung ist durch Einkauf umgesetzt bzw. angestossen | genaue Mengenlogik spaeter klaeren | offen | bestaetigt |
| REG-EK-010-012 | gw5, t11, end_fa | Massnahme FA-Verschiebung wird entschieden | Einkauf setzt bzw. veranlasst die Verschiebung des Fertigungsauftrags; bei vorhandenen Reservierungsposten erzwingt der Verschiebeversuch vorher den Storno des Reservierungspostens durch die verschiebende Person | Fertigungsauftrag, Bedarfstermin, Fehlteil, Reservierungsposten | Verantwortlicher Einkaeufer / Produktion | FA-Verschiebung ist durch Einkauf umgesetzt bzw. angestossen; Reservierungspostenlogik wird in EK-012/MW-002/MW-004 sichtbar | Detailabstimmung mit Produktion bleibt spaetere Schnittstellenfrage | Thomas 2026-06-15 | bestaetigt |
| REG-EK-010-013 | gw5, t12, end_va | Massnahme Verkaufsauftragsverschiebung wird entschieden | Einkauf setzt bzw. veranlasst die Verschiebung des Verkaufsauftrags; bei vorhandenen Reservierungsposten erzwingt der Verschiebeversuch vorher den Storno des Reservierungspostens durch die verschiebende Person | Verkaufsauftrag, Kundentermin, Fehlteil, Reservierungsposten | Verantwortlicher Einkaeufer / Projektleitung | VA-Verschiebung ist durch Einkauf umgesetzt bzw. angestossen; Reservierungspostenlogik wird in EK-012/MW-002/MW-004 sichtbar | Detailabstimmung mit Projektleitung bleibt spaetere Schnittstellenfrage | Thomas 2026-06-15 | bestaetigt |
| REG-EK-010-014 | t13, end_fm | Massnahme ist entschieden und durch Einkauf umgesetzt bzw. angestossen | Einkauf aktualisiert die Rueckwirkung der Massnahme im Fehlteilemanagement; die Massnahme beeinflusst auch die Reservierungen unmittelbar | Fehlteilsituation, Massnahme, offene Versorgungslage, Prioritaet, Terminlage, Reservierungslage | Einkauf / Fehlteilemanagement / Materialwirtschaft | Versorgungslage, Prioritaet, Terminlage oder Reservierungslage wird im Fehlteilemanagement sichtbar beeinflusst und nachverfolgbar | Detailablauf gehoert zu EK-012 und MW-002/MW-003/MW-004 | offen | bestaetigt |

## Regelinterview-Fragen fuer spaeter
- Welche Felder definieren "Liefertermin ueberschritten, Ware nicht eingegangen"?
- Wird jede ueberfaellige Bestellung angemahnt oder gibt es Ausschlusskriterien?
- Nach welcher Frist wird eine weitere Lieferanmahnung gesendet?
- Nach welcher Frist erfolgt der Anruf?
- Wird der Telefonkontakt dokumentiert?
- Wie bildet EK-012 den unmittelbaren Einfluss der Massnahmen auf Versorgungslage, Prioritaet, Terminlage und Reservierungslage konkret ab?
- Keine offene Frage mehr zum Storno-Objekt bei FA-/VA-Verschiebung: Es wird kein Beleg storniert, sondern ein Reservierungsposten.
- Welche Detaildaten nutzt der Reservierungslauf, um nach Neubestellung oder Zusatzbestellung wieder zu reservieren?
