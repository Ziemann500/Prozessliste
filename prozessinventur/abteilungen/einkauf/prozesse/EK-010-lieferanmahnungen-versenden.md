---
id: EK-010
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: Lieferanmahnungen versenden
status: beschrieben
vollstaendigkeit_pct: 85
owner_rolle: Einkaeuferin (Kollegin 3)
letzte_aktualisierung: 2026-06-15
---

# Lieferanmahnungen versenden

## Kurzbild
- Zweck / Ergebnis: Lieferanten mit ueberfaelligen Bestellungen werden per Lieferanmahnung kontaktiert.
- In Scope: Manueller Start durch Einkauf, systemunterstuetztes Finden betroffener Bestellungen, systemunterstuetztes Senden der Lieferanmahnungen, weitere Lieferanmahnung, letzte Eskalation per Anruf.
- Out of Scope: Auftragsbestaetigung / Terminpflege (-> EK-008), Fehlteileliste und Fehlteile-Meeting (-> EK-012).

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Procure2Stock, Make2Stock, ETO
- Vorprozess(e): EK-008 AB pflegen
- Folgeprozess(e): EK-008 bei neuem Liefertermin; EK-012 Fehlteileliste und Fehlteile-Meeting bei ueberfaelligem Artikel mit anschliessender Massnahmeentscheidung analog EK-008; EK-024 Storno, EK-006 Neubestellung, Zusatzbestellung der Fehlmenge, Verschiebung Fertigungsauftrag oder Verkaufsauftrag; EK-021 Liefertermin vorziehen bei Fehlteilen
- Trigger: Einkaeuferin startet die Lieferanmahnroutine manuell im Rahmen der regelmaessigen Lieferueberwachung.

## Input
- Input 1: Bestellungen mit ueberschrittenem bestaetigtem Liefertermin in Navision
- Input 2: Wareneingangsstatus

## Output
- Output 1: Lieferanmahnung per Mail an Lieferanten
- Output 2: Weitere Lieferanmahnung, wenn keine Antwort erfolgt
- Output 3: Anruf beim Lieferanten als letzte Eskalation
- Output 4: Ggf. neuer Liefertermin vom Lieferanten (-> wird in EK-008 erfasst)
- Output 5: Ggf. Uebergabe an EK-012, wenn der Artikel ueberfaellig ist; danach wird eine Massnahme analog EK-008 entschieden
- Output 6: Ggf. Folgeprozess EK-021, wenn ein Fehlteil vorliegt und versucht wird, den Liefertermin vorzuziehen
- Output 7: Entschiedene Massnahme: Storno und Bestellung woanders, Zusatzbestellung der eventuellen Fehlmenge, Verschieben des Fertigungsauftrags oder Verschieben des Verkaufsauftrags

## Rollen
- Hauptrolle / Owner: Einkaeuferin (Kollegin 3)
- Beteiligte Rollen: Navision als unterstuetzendes System
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Routine fuer Lieferueberwachung und Mailversandunterstuetzung
- Wichtige Datenobjekte / Felder: bestaetigter Liefertermin, Wareneingangsstatus, Bestellung, Lieferant, Mailadresse

## Wesentliche Schritte
1. Einkaeuferin startet die Lieferanmahnroutine manuell.
2. Navision unterstuetzt beim Finden der betroffenen Bestellungen mit ueberschrittenem bestaetigtem Liefertermin ohne Wareneingang.
3. Einkauf initiiert das Senden der Lieferanmahnungen; Navision unterstuetzt beim Versand.
4. Wenn der Lieferant nicht antwortet, wird eine weitere Lieferanmahnung gesendet.
5. Als letzte Eskalation ruft der Einkauf den Lieferanten an.
6. Wenn der Artikel ueberfaellig ist, erfolgt die Uebergabe an EK-012 Fehlteileliste / Fehlteile-Meeting.
7. Nach der Uebergabe an den Fehlteileprozess wird eine Massnahme analog EK-008 AB-Pflege entschieden.
8. Der Einkauf setzt die entschiedene Massnahme um, weil er fuer die Versorgung verantwortlich ist.
9. Moegliche Massnahmen sind Storno der Bestellung und Bestellung woanders, Zusatzbestellung der eventuellen Fehlmenge, Verschieben des Fertigungsauftrags oder Verschieben des Verkaufsauftrags.
10. Die Massnahmen haben unmittelbaren Einfluss auf das Fehlteilemanagement, weil sie die offene Versorgungslage, Prioritaet oder Terminlage des Fehlteils veraendern.
11. Die Nachverfolgung der Massnahmen wird letztlich ueber das Fehlteilemanagement sichergestellt.
12. Bei Fehlteilen wird versucht, den Liefertermin vorzuziehen.

## Entscheidungen und Regeln
- Regel: Routine wird manuell durch Einkauf gestartet.
- Regel: Navision ermittelt bzw. zeigt die anmahnfaelligen Bestellungen.
- Regel: Das Senden der Lieferanmahnungen wird vom Einkauf initiiert und durch Navision unterstuetzt.
- Regel: Bei fehlender Antwort bekommt der Lieferant eine weitere Lieferanmahnung.
- Regel: Letzte Eskalation ist ein Anruf beim Lieferanten.
- Regel: Uebergabe an EK-012 erfolgt in EK-010 nur, wenn der Artikel ueberfaellig ist.
- Regel: Nach Uebergabe an EK-012 muss eine Massnahme analog zur Entscheidung bei EK-008 AB-Pflege entschieden werden.
- Regel: Bestaetigte Massnahmeoptionen sind Storno der Bestellung und Bestellung woanders, Zusatzbestellung der eventuellen Fehlmenge, Verschieben des Fertigungsauftrags oder Verschieben des Verkaufsauftrags.
- Regel: Die Umsetzung der entschiedenen Massnahmen liegt beim Einkauf, weil der Einkauf die Versorgungsverantwortung traegt.
- Regel: Die Massnahmen haben unmittelbaren Einfluss auf das Fehlteilemanagement.
- Regel: Die Nachverfolgung der Massnahmen wird ueber das Fehlteilemanagement sichergestellt.
- Regel: Bei Fehlteilen wird versucht, den Liefertermin vorzuziehen.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Keine ueberfaelligen Bestellungen vorhanden; Prozess endet ohne Versand.
- Variante: Lieferant nennt neuen Termin; Terminpflege laeuft ueber EK-008.
- Eskalation: Wenn der Lieferant nicht antwortet, wird eine weitere Lieferanmahnung gesendet.
- Letzte Eskalation: Wenn weiterhin keine Antwort erfolgt, ruft der Einkauf den Lieferanten an.
- Eskalation: Uebergabe an EK-012 bei ueberfaelligem Artikel; danach Massnahmeentscheidung analog EK-008 mit vier bestaetigten Optionen.
- Abgrenzung: Bei Fehlteilen wird versucht, den Liefertermin vorzuziehen.

## Offene Fragen
- Frage 1: Wird ein Telefonkontakt dokumentiert?
- Frage 2: Wer kontrolliert das Ergebnis der Routine bzw. Versandfehler?
- Frage 3: Wie bildet EK-012 den unmittelbaren Einfluss der Massnahmen auf Versorgungslage, Prioritaet und Terminlage konkret ab?

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-15
- Statusbegruendung: Startart, Systemunterstuetzung, Eskalationspfad analog EK-009, Uebergabe an EK-012 bei Ueberfaelligkeit, anschliessende Massnahmeentscheidung analog EK-008 mit vier bestaetigten Optionen, Umsetzungsverantwortung Einkauf, unmittelbare Rueckwirkung auf das Fehlteilemanagement, Nachverfolgung ueber Fehlteilemanagement und Abgrenzung zu EK-021 bei Fehlteilen beschrieben.
- Naechster Vertiefungsschritt: Detailfristen und Dokumentation des Telefonkontakts spaeter klaeren.
