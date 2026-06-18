# Prozessebenen

## Grundidee
Die Prozessinventur berücksichtigt sowohl Hierarchieebenen innerhalb einer 
Abteilung als auch abteilungsübergreifende End-to-End-Zusammenhänge.

## E2E-Overlay
E2E bezeichnet den abteilungsübergreifenden Zusammenhang vom auslösenden 
Bedarf bis zum wirksamen Ergebnis.
Beispiele:
- Bedarf → Einkauf → Wareneingang → Lagerbereitstellung
- Reklamation → Einkaufsklärung → Lagerkorrektur

E2E ist keine zusätzliche Hierarchiestufe innerhalb der Abteilung, sondern 
eine übergreifende Sicht.

## L1 Bereich / Domäne
Die organisatorische Domäne.
Hier zunächst:
- Einkauf
- Lager

## L2 Prozessgruppe / Hauptprozess
Mehrere zusammengehörende Prozesse innerhalb eines Themenfelds.
Beispiele:
- Anfragewesen
- Wareneingang
- Inventur

## L3 Prozess / Teilprozess
Ein klar abgrenzbarer Prozess mit eigenem Zweck, Trigger und Output.
Beispiele:
- Anfrage aus Bestellvorschlag erzeugen
- Wareneingang buchen
- Bestandskorrektur durchführen

## L4 Aktivität
Ein wesentlicher Schritt innerhalb eines L3-Prozesses.
Beispiele:
- Lieferanten auswählen
- Menge prüfen
- Lagerplatz bestimmen

## L5 Task
Feingranularer Arbeitsschritt oder Regelanwendung.
Beispiele:
- Buchungsmaske öffnen
- Chargennummer erfassen
- Rückfrage an Lieferanten senden

## Zieltiefe dieser Phase
- L2/L3 vollständig inventarisieren
- L4 nur dort explizit erfassen, wo die Abgrenzung sonst unscharf bleibt
- L5 nur bei kritischen Regeln, Ausnahmen oder manuellen Sonderhandlungen
- E2E-Übergaben immer als Kontext mitführen

## Entscheidungsregel
Wenn ein Schritt
- einen eigenen Trigger hat,
- einen eigenen Output erzeugt und
- organisatorisch oder logisch separat geführt wird,
dann eher als eigener L3-Prozess erfassen.

Wenn ein Schritt nur ein notwendiger Teil eines übergeordneten Prozesses ist, 
dann als L4/L5 belassen.
