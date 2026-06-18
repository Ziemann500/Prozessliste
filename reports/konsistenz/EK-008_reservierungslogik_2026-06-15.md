# Konsistenzpruefung EK-008 - Reservierungslogik

Datum: 2026-06-15

## Pruefumfang
- EK-008 Auftragsbestaetigung pflegen
- EK-008 Regeldatei
- EK-008 Layout-XML
- Abgleich gegen geklaerte Reservierungspostenlogik aus EK-012/MW-002/MW-004

## Ergebnis
- EK-008 ist konsistent mit der geklaerten Reservierungspostenlogik.
- EK-008 prueft fachlich nur, ob eine Preis-, Mengen- oder Terminabweichung eine Reservierung betrifft.
- Bei betroffener Reservierung werden je nach Auftragsart Produktionsleiter oder Projektleiter sowie immer der Einkaeufer informiert.
- EK-008 modelliert keinen Storno eines Reservierungspostens. Das ist korrekt, weil der Reservierungsposten-Storno erst im Verschiebungspfad von EK-012/MW relevant wird.
- Keine falsche Formulierung `Beleg stornieren` in EK-008 gefunden.

## Technische Pruefung
- BPMN-MD EK-008: validiert
- Layout-XML EK-008: validiert
- Optikpruefung mit `$bpmn-optik-pruefer`: 10,0/10; Gate 9,5 bestanden

## Resthinweis
- Konkreter Referenzfall einer AB mit Abweichung bleibt fuer spaetere Validierung offen.
- Detailregeln zur Bewertung von Preis-, Mengen- und Terminabweichungen bleiben spaetere Regeldatenbank.
