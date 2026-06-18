---
id: EK-007
abteilung: Einkauf
ebene: L3
cluster: Bestellung / Freigabe / Ausloesung
prozessname: Sonderbestellung durchfuehren
status: beschrieben
vollstaendigkeit_pct: 96
owner_rolle: Einkaeuferin (Kollegin 3)
letzte_aktualisierung: 2026-06-10
---

# Sonderbestellung durchfuehren

## Kurzbild
- Zweck / Ergebnis: Beschaffung von Teilen ohne Navision-Artikelnummer auf Basis einer genehmigten Bedarfsmeldung.
- In Scope: Empfang einer in CWA genehmigten Bedarfsmeldung, manuelle Bestellanlage in Navision, durch Einkauf initiierter Versand an Lieferant, anschliessende AB- und Lieferterminverfolgung.
- Out of Scope: Wareneingang, BPMN-Dokumentation in CWA.

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestellung / Freigabe / Ausloesung
- E2E-Kontext: Procure2Stock, ETO, Service
- Vorprozess(e): Bedarf fuer Teil ohne Artikelnummer entsteht; Bedarfsmeldung wird in CWA beantragt und genehmigt.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-010 Lieferanmahnung, falls Termin ausbleibt oder kritisch wird.
- Trigger: Vollstaendig genehmigte Bedarfsmeldung aus dem CWA-Einkaufsworkflow erreicht Kollegin 3 im Einkauf.

## Input
- In CWA genehmigte Bedarfsmeldung fuer Sonderbestellung.
- Detaillierte zu bestellende Teile: Beschreibung, Menge, ggf. Lieferant, Kostenstelle, Antragsteller.
- Freigabe durch Abteilungsleiter bis 500 EUR oder zusaetzliche GL-Freigabe ueber 500 EUR.
- Navision-Daten fuer Bestellanlage und Lieferantenbezug.

## Output
- Bestellung in Navision angelegt, Nummernserie "Sonderxxxx".
- Bestelldaten aus der Bedarfsmeldung manuell in die Navision-Bestellung uebertragen.
- Bestellung per Navision-Mailroutine oder als Webbestellung an Lieferanten gesendet.
- Auftragsbestaetigung und Liefertermin werden wie bei normalen Bestellungen nachverfolgt.
- CWA-Workflow ist mit Beendigungsstatus abgeschlossen.

## Rollen
- Hauptrolle / Owner: Einkaeuferin (Kollegin 3 im Einkauf)
- Beteiligte Rollen: Antragsteller, Abteilungsleiter, Geschaeftsleitung
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: CWA fuer Sonderbestellungsworkflow und Genehmigung; Navision fuer Bestellanlage und Nachverfolgung.
- CWA: Programm zur Dokumentation der Prozesse in BPMN und operatives Programm fuer Einkaufsworkflows bei Sonderbestellungen.
- Schnittstelle CWA -> Navision: manuelle Uebertragung durch Kollegin 3.
- Wichtige Datenobjekte / Felder: Bedarfsmeldung, Bestellnummer "Sonderxxxx", Genehmigungsstatus, Beendigungsstatus, Antragsteller, Kostenstelle.
- Relevante Stammdaten: kein Artikelstamm erforderlich, da kein Navision-Artikel vorhanden ist; Lieferant muss fuer die Bestellung verwendbar sein und wird bei Bedarf angelegt.

## Wesentliche Schritte
1. Eine Person mit Bedarf meldet ein zu beschaffendes Teil ohne Artikelnummer in CWA.
2. Die Bedarfsmeldung wird in CWA freigegeben: Abteilungsleiter bis 500 EUR, ueber 500 EUR zusaetzlich Geschaeftsleitung.
3. Erst nach vollstaendiger Genehmigung geht der CWA-Vorgang an Kollegin 3 im Einkauf.
4. Kollegin 3 prueft in CWA, ob die Bedarfsmeldung ausreichend bestellfaehig ist.
5. Kollegin 3 uebertraegt die Daten manuell in Navision.
6. Die Bestellung wird mit eigener Nummernserie "Sonderxxxx" angelegt.
7. Die Bestellung wird durch den Einkauf per Navision-Mailroutine oder als Webbestellung an den Lieferanten gesendet.
8. Auftragsbestaetigung und Liefertermin werden wie bei normalen Bestellungen nachverfolgt.
9. In CWA zeigt ein Status die Beendigung des Workflows an.

## Entscheidungen und Regeln
- Prozessregel: Sonderbestellungen betreffen Teile ohne Navision-Artikelnummer.
- Prozessregel: Sonderbestellungen werden in Navision mit eigener Nummernserie "Sonderxxxx" angelegt.
- Prozessregel: Ueber 500 EUR ist GL-Freigabe notwendig, bevor der Vorgang an den Einkauf geht.
- Prozessregel: AB- und Lieferterminverfolgung fuer Sonderbestellungen entspricht normalen Bestellungen.
- Kontrollregel: In CWA gibt es einen Status, der die Beendigung des Sonderbestellungsworkflows anzeigt.
- Entscheidung: Ist die Bedarfsmeldung vollstaendig und genehmigt genug, um daraus eine Bestellung anzulegen?
- Versandregel: Sonderbestellungen werden per Navision-Mailroutine oder als Webbestellung an den Lieferanten gesendet.
- Medienbruch: CWA-Workflow und Bestellanlage in Navision sind manuell verbunden.

## Varianten, Ausnahmen und Fehlerfaelle
- Ausnahme: Bedarfsmeldung ist unvollstaendig oder nicht bestellfaehig; dann wird der Vorgang abgebrochen und beendet. Der Artikel muss neu beantragt werden.
- Ausnahme: Lieferant ist unbekannt oder nicht in Navision verwendbar; dann wird der Lieferant angelegt und die Sonderbestellung danach fortgesetzt.
- Ausnahme: Abteilungsleiter oder Geschaeftsleitung ist fuer Freigabe nicht verfuegbar.
- Risiko: Wenn der Beendigungsstatus in CWA nicht gepflegt oder kontrolliert wird, koennen genehmigte Bedarfsmeldungen liegen bleiben.

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd
- Kurzablauf: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: unregelmaessig, anlassbezogen.
- Kontrollpunkt: CWA hat einen Status, der die Beendigung des Workflows anzeigt.

## Risiken, Probleme, Hinweise
- CWA-Klaerung 2026-06-10: CWA ist sowohl Programm zur Dokumentation der Prozesse in BPMN als auch operatives Programm fuer Einkaufsworkflows bei Sonderbestellungen.
- Pain Point: Manuelle Uebertragung in Navision ist fehleranfaellig.
- Kontrollpunkt: CWA hat einen Status, der die Beendigung des Workflows anzeigt.

## Offene Fragen
- Frage 1 (geklaert 2026-06-10): Die genehmigte Bedarfsmeldung fuer Sonderbestellungen wird in CWA abgewickelt und an Kollegin 3 im Einkauf uebergeben.
- Frage 2 (geklaert 2026-06-15): Das Senden ist keine Systemroutine, sondern wird vom Einkauf initiiert. Versandweg ist Navision-Mailroutine oder Webbestellung.
- Frage 3 (geklaert 2026-06-10): In CWA gibt es einen Status, der die Beendigung des Workflows anzeigt.
- Frage 4 (geklaert 2026-06-15): Bei unbekanntem oder nicht verwendbarem Lieferanten wird der Lieferant angelegt. Bei unvollstaendiger oder nicht bestellfaehiger Bedarfsmeldung wird der Vorgang abgebrochen und beendet; der Artikel muss neu beantragt werden.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-10
- Statusbegruendung: Einkaufsseitiger Ablauf ist beschrieben; CWA-Rolle als BPMN-Dokumentation und operativer Sonderbestellungsworkflow ist geklaert; Beendigungsstatus in CWA dokumentiert.
- Naechster Vertiefungsschritt: Konkreten Referenzfall fuer EK-007 validieren.
