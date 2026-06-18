---
regeldatei_fuer_prozess: EK-011
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-011-angebots-anmahnungen-versenden.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-16
---

# Prozessregeln EK-011 - Angebots-Anmahnungen versenden

## Hinweis
Diese Datei ist ein fachlich vorgefuellter Arbeitsstand.
Die Regeln bilden nur die fuer Prozessverstaendnis und spaetere BPMN-Gateways notwendigen Entscheidungen ab.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Naechste beste Frage: BPMN-XML fuer EK-011 erzeugen und optisch pruefen.
- Offene Muss-Fragen: keine fuer BPMN; der genaue Schwellwert fuer "dauerhaft" bleibt Detailregel.

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-011-001 | gw1 | offene Anfrage ohne Angebot | Angebots-Anmahnung fruehestens 5 bis 7 Tage nach Anfrageversand | Datum des Anfrageversands, Angebotsstatus | Einkauf | Anfrage darf zur Anmahnung weitergeprueft werden oder bleibt offen | keine | offen | bestaetigt |
| REG-EK-011-002 | gw2 | Anfrage ist grundsaetzlich anmahnbar | Anfragen werden nur angemahnt, wenn noch nicht eingekauft wurde | Anfragestatus, Beschaffungsstand | Einkauf | bei bereits erfolgtem Einkauf keine Anmahnung; sonst Anmahnart festlegen | keine | offen | bestaetigt |
| REG-EK-011-003 | t3 | Anmahnung ist erforderlich | Ausfuehrungsprioritaet: zuerst Kollegin 3, dann die Person, die die Anfrage versendet hat, danach ein anderer Einkaeufer | interne Arbeitsverteilung, Anfragebezug, versendende Person | Einkauf | ausfuehrende Person steht nach Prioritaet fest | Personenvarianten werden in BPMN als gemeinsame Lane `Einkauf` dargestellt | offen | bestaetigt |
| REG-EK-011-004 | gw3 | Anmahnung ist erforderlich | Als Anmahnart kann Telefonat, manuelle Mail oder erneuter Versand der urspruenglichen Anfrage gewaehlt werden | Anfrage, Lieferant, Dringlichkeit, Arbeitsweise | Einkauf | passender Anmahnkanal wird genutzt | Detailkriterien fuer Kanalwahl spaeter klaeren | offen | bestaetigt |
| REG-EK-011-005 | t6/t7 | erneuter Versand der urspruenglichen Anfrage wird gewaehlt | In Navision wird der Sendehaken entfernt; danach wird eine Funktion aufgerufen, die saemtliche Anfragen ohne Sendehaken versendet | Navision Anfrage, Feld Sendehaken | Einkauf / Navision-Routine | urspruengliche Anfrage wird erneut versendet | Sammelfunktion versendet alle Anfragen ohne Sendehaken, nicht nur zwingend eine einzelne Anfrage | offen | bestaetigt |
| REG-EK-011-006 | gw4/ex6/t10/end_supplier_block | Lieferant gibt dauerhaft kein Angebot ab | Einer der Einkaeufer entscheidet die Sperre; Lieferant wird gesperrt; bei Bedarf wird bei anderem Lieferanten gekauft | Lieferantenreaktion, Angebotsstatus, Beschaffungsbedarf, Kreditorenkarte | Einkauf | Lieferantensperre wird sichtbar an EK-022 / Kreditorenkarte uebergeben | genauer Schwellwert fuer "dauerhaft" bleibt spaetere Detailregel | offen | bestaetigt |
| REG-EK-011-007 | gw4/end_offer/end_ordered | Angebots-Anmahnung wurde durchgefuehrt oder Beschaffungsstand wurde geprueft | Der Prozess ist endgueltig abgeschlossen, wenn das Angebot eingetragen wurde oder wenn das Teil bestellt ist und damit kein Angebot mehr notwendig ist | Angebotsstatus, Beschaffungsstand, Bestellung | Einkauf | Prozess endet mit `Angebot eingetragen` oder `Teil bestellt` | keine | offen | bestaetigt |
