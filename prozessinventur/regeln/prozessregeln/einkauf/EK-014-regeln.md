---
regeldatei_fuer_prozess: EK-014
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-16
---

# Prozessregeln EK-014 - Hersteller-Lieferantenmatrix pflegen

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Regelinterview angelegt.
Regeln werden nicht aus der Inventur geraten, sondern im Interview bestaetigt.

## Interviewstand
- Status: in Bearbeitung
- Naechste beste Frage: BPMN-Zeichnung erzeugen und optisch pruefen.
- Offene Muss-Fragen: keine fuer BPMN-Grundmodell

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-014-001 | start/t1 | Neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten liegt vor | Die Hersteller-Lieferantenmatrix wird zur Pruefung aufgerufen | Lieferanteninformation, Besuchsinformation, Lieferantenmitteilung | Einkaeufer | Pruefanlass fuer Matrixpflege ist erkannt | keine | Neuer Lieferant meldet Herstellervertretung | bestaetigt |
| REG-EK-014-002 | gw1/t2 | Pruefanlass liegt vor | Die Matrix folgt der Realitaet: Wenn ein Lieferant Vertragsdistributor fuer einen Hersteller ist, wird diese Zuordnung in der Matrix hinterlegt. Wenn keine reale Vertragsdistributor-Beziehung betroffen ist, wird die Matrix nicht geaendert. | Lieferanteninformation, Herstellerartikel, Lieferantenstamm, bisherige Matrix, reale Vertragsdistributor-Beziehung | Einkaeufer | Matrix wird angepasst oder bewusst nicht geaendert | Lieferantensperre erfordert keine Matrixanpassung; Broker werden ueber Kreditorenkarte "Nicht anfragen" aus automatischer Anfrage herausgenommen | Vertragsdistributor fuer Hersteller | bestaetigt |
| REG-EK-014-003 | t3 | Matrix muss angepasst werden | Die Einkaeufer pflegen die Zuordnung in Navision; nur hinterlegte Lieferanten erscheinen als Anfrageziel | Navision Hersteller-Lieferantenmatrix, Herstellerartikel, Lieferant, Vertragsdistributor-Beziehung | Einkaeufer | aktualisierte Matrix und ggf. automatisch erzeugte Lieferanteneintraege | echte Entfernung wirkt zeitverzoegert; Sperre fuehrt nicht automatisch zu Matrixanpassung | Vertragsdistributor wird hinterlegt | bestaetigt |
| REG-EK-014-004 | gw3/t4/end_ok | Matrix wurde geprueft oder angepasst | Der Vorgang ist fachlich fertig, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind | Hersteller, Vertragsdistributoren, Navision Hersteller-Lieferantenmatrix | Einkaeufer | Prozess endet mit vollstaendiger Vertragsdistributoren-Zuordnung zum Hersteller | gesperrte Lieferanten fuehren nicht automatisch zur Matrixanpassung; automatisch erzeugte Zeilen verschwinden zeitverzoegert nach Funktionsaufruf | Hersteller hat alle bekannten Vertragsdistributoren hinterlegt | bestaetigt |
| REG-EK-014-005 | ex4/gw2 | Lieferant wird gesperrt | Bei einer Lieferantensperre muss die Hersteller-Lieferantenmatrix nicht angepasst werden | Lieferantensperre, Lieferantenstamm, Hersteller-Lieferantenmatrix | Einkaeufer | Matrix bleibt unveraendert; Sperre wirkt ausserhalb der Matrix | echte Entfernung aus der Matrix ist ein getrennter Pfad | Lieferant wird gesperrt, Matrix bleibt unveraendert | bestaetigt |
| REG-EK-014-006 | ex5/gw2 | Lieferant wird echt aus der Matrix entfernt | Laufende Anfragen laufen zu Ende. Die Wirkung erfolgt zeitverzoegert; automatisch erzeugte Zeilen verschwinden beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs". Diese Funktion wird einmal woechentlich von einem Einkaeufer aufgerufen. | Hersteller-Lieferantenmatrix, laufende Anfragen, automatisch erzeugte Lieferantenzeilen, Funktion "Erweiterung des Lieferantenkatalogs" | Einkaeufer | Entfernung bricht laufende Anfragen nicht ab; Systembereinigung erfolgt zeitverzoegert nach woechentlichem Funktionsaufruf | keine fuer Owner/Takt | Lieferant ist nicht mehr Vertragsdistributor | bestaetigt |
| REG-EK-014-007 | ex6/gw2 | Lieferant ist Broker | Broker werden nicht automatisch angefragt. Auf der Kreditorenkarte wird "Nicht anfragen" hinterlegt. Broker-Anfragen werden manuell erstellt. | Kreditorenkarte, Feld "Nicht anfragen", Broker-Lieferant, manuelle Anfrage | Einkaeufer | Broker wird von automatischer Anfrage ausgeschlossen; Anfrage erfolgt manuell | keine fuer Broker-Ausnahme | Broker wird auf Kreditorenkarte markiert | bestaetigt |
| REG-EK-014-008 | gw1/t3 | Vertragsdistributor-Eigenschaft ist unklar | Der Einkaeufer prueft auf der Herstellerseite nach, ob der Lieferant Vertragsdistributor fuer den Hersteller ist. | Herstellerseite, Lieferanteninformation, Herstellerbezug | Einkaeufer | Vertragsdistributor-Eigenschaft ist bestaetigt oder nicht bestaetigt und kann fuer die Matrixentscheidung genutzt werden | keine weitere Ausnahme bestaetigt | Herstellerseite zeigt Vertragsdistributor | bestaetigt |
