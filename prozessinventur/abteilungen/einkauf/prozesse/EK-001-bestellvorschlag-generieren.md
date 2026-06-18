---
id: EK-001
abteilung: Einkauf / Materialwirtschaft
ebene: L3
cluster: Bedarf und Entstehung im Bestellvorschlag
prozessname: Bestellvorschlag aus Planungslauf-Output erzeugen
status: beschrieben
vollstaendigkeit_pct: 88
owner_rolle: Einkauf / Materialwirtschaft
letzte_aktualisierung: 2026-06-13
---

# Bestellvorschlag aus Planungslauf-Output erzeugen

## Kurzbild
- Zweck / Ergebnis: In Navision wird ein bearbeitbarer Bestellvorschlag erzeugt, der neue noch nicht zugeordnete Bedarfe aus dem Planungslauf sichtbar macht.
- In Scope: Uebernahme des Outputs aus MW-001, Anzeige der Bedarfe im Bestellvorschlag, Abgrenzung gegen andere bereits vorhandene Bestellvorschlaege.
- Out of Scope: Der naechtliche Planungslauf selbst, Bewertung der Bedarfe, Mengenentscheidung, Anfrage, Bestellungsausloesung.

## Einordnung
- Abteilung: Einkauf / Materialwirtschaft
- Ebene: L3
- Cluster: Bedarf und Entstehung im Bestellvorschlag
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): MW-001 Planungslauf durchfuehren
- Folgeprozess(e): EK-002 Bedarfe verteilen, EK-003 Einkaufsmenge festlegen
- Trigger: Bestellvorschlag wird in Navision geoeffnet bzw. erzeugt.

## Input
- Input 1: Angezeigter Bedarf aus dem Output des Planungslaufs MW-001.
- Input 2: Vorhandene Bestellvorschlaege in Navision.
- Input 3: Nummern / Positionen der Bedarfe, die bereits in anderen Bestellvorschlaegen enthalten sind.

## Output
- Output 1: Bestellvorschlag in Navision mit noch nicht anderweitig enthaltenen Bedarfen.
- Output 2: Zeitliche Bedarfsspalten 0M, 1M, 2M, 3M, 4M, 5M, 6M und Allzeitbedarf.

## Rollen
- Hauptrolle / Owner: Einkauf / Materialwirtschaft
- Beteiligte Rollen: Einkaufsleiter, Einkaeufer
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Bestellvorschlag (custom)
- Wichtige Datenobjekte / Felder: Bedarf, Bedarfsnummer / Positionsnummer, Bestellvorschlag, Zeitraster-Spalten 0M bis 6M und Allzeitbedarf
- Relevante Stammdaten / Belege: Bedarfsergebnis aus MW-001, bestehende Bestellvorschlaege

## Wesentliche Schritte
1. MW-001 erzeugt im Planungslauf die Bedarfsergebnisse mit den Spalten 0M bis 6M und Allzeitbedarf.
2. In Navision wird ein Bestellvorschlag geoeffnet bzw. erzeugt.
3. EK-001 uebernimmt den angezeigten Bedarf aus dem Output von MW-001.
4. Das System prueft, welche Bedarfe anhand ihrer Nummer noch in keinem anderen Bestellvorschlag enthalten sind.
5. Nur diese noch nicht anderweitig enthaltenen Bedarfe werden im aktuellen Bestellvorschlag angezeigt.
6. Der Einkauf arbeitet danach mit dem angezeigten Bestellvorschlag weiter.

## Entscheidungen und Regeln
- Regel / Logik: In Navision koennen beliebig viele Bestellvorschlaege geoeffnet werden.
- Regel / Logik: EK-001 zeigt nur Bedarfe an, deren Nummer noch in keinem anderen Bestellvorschlag enthalten ist.
- Regel / Logik: Die Spalten 0M bis 6M und Allzeitbedarf stammen fachlich aus MW-001.
- Manuelle Ermessensentscheidungen: keine in diesem Prozess.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Mehrere Bestellvorschlaege koennen parallel existieren.
- Ausnahme: Wenn ein Bedarf bereits in einem anderen Bestellvorschlag enthalten ist, wird er im aktuellen Bestellvorschlag nicht erneut angezeigt.
- Eskalation: Technische Fehler des Planungslaufs gehoeren zu MW-001 bzw. zur Laufkontrolle, nicht zu EK-001.
- Medienbruch / Nebenliste: keine bekannt.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch?: noch offen
- Was war besonders?: noch offen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: keine eigene Kennzahl dokumentiert
- Fristen / SLA / Zielwerte: keine eigene Frist dokumentiert
- Prozessfrequenz: taeglich bzw. bei Arbeit mit Bestellvorschlaegen

## Risiken, Probleme, Hinweise
- ERP-kritisch: Die Eindeutigkeit der Bedarfsnummern und die Pruefung gegen andere Bestellvorschlaege sind zentral, damit Bedarfe nicht doppelt oder gar nicht bearbeitet werden.
- Hinweis: Der frueher in EK-001 dokumentierte naechtliche Planungslauf wird jetzt als MW-001 abgegrenzt.
- Vermutete Luecke in der Beschreibung: Verhalten bei falsch zugeordneten oder versehentlich geloeschten Bedarfen in mehreren Bestellvorschlaegen ist noch offen.

## Offene Fragen
- Frage 1 (geklaert 2026-06-13): Der naechtliche Planungslauf gehoert fachlich zur Materialwirtschaft und wird als MW-001 abgegrenzt.
- Frage 2 (geklaert 2026-06-13): EK-001 erzeugt aus dem Output von MW-001 den Bestellvorschlag.
- Frage 3 (geklaert 2026-06-13): Der Input von EK-001 ist der im Bestellvorschlag angezeigte Bedarf.
- Frage 4 (geklaert 2026-06-13): Output sind die Spalten 0M bis 6M und Allzeitbedarf.
- Frage 5 (geklaert 2026-06-13): Navision kann beliebig viele Bestellvorschlaege oeffnen; EK-001 holt alle Bedarfe, die von der Nummer her noch in keinem anderen Bestellvorschlag enthalten sind.
- Frage 6 (offen): Was passiert, wenn ein Bedarf faelschlich in einem anderen Bestellvorschlag liegt oder dort geloescht wurde?

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-13
- Statusbegruendung: Vorprozess MW-001, Input, Output, Systemlogik mit mehreren Bestellvorschlaegen und Nummernabgleich sind beschrieben.
- Naechster Vertiefungsschritt: Klaeren, wie Fehler bei mehrfachen Bestellvorschlaegen erkannt und korrigiert werden.
