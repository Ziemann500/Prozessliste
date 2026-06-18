---
name: bpmn-rueckfuehrungs-pruefer
description: Prueft Befunde aus Prozessaufnahme, Regeln, BPMN-XML, Layout-XML, Zeichnung, Beschreibungs-PDF, ERP-/E2E-Pruefung oder externer Bewertung und bestimmt die richtige Ursprungsebene fuer die Korrektur. Verwenden nach Review-, Optik-, Konsistenz-, Fit-Gap- oder Bewertungsbefunden, bevor fachliche Inhalte in abgeleiteten Artefakten geaendert oder neu erzeugt werden.
argument-hint: "<Befund oder Prozess-ID optional>"
arguments:
  - scope
---

# Skill: BPMN-Rueckfuehrungs-Pruefer

## Zweck

Dieser Skill verhindert, dass Fehler nur im sichtbaren Symptom korrigiert
werden, waehrend die eigentliche Quelle falsch bleibt.

Er bestimmt fuer jeden Befund die richtige Ursprungsebene:

```text
Inventur / Prozessaufnahme
  -> Prozessdefinition
  -> Regeldatei / Gateway-Logik
  -> BPMN-MD / Modell-XML
  -> Layout-XML / Optik
  -> Zeichnungs-PDF
  -> Beschreibungs-PDF
  -> Status / Bericht / ZIP
```

Grundsatz: Ein abgeleitetes Artefakt darf nicht zur Quelle gemacht werden,
wenn die fachliche Quelle unvollstaendig oder falsch ist.

## Wann anwenden

Verwende diesen Skill verpflichtend:

- nach externen Bewertungen von Zeichnungen oder Beschreibungen
- nach Befunden aus `bpmn-optik-pruefer`
- nach Befunden aus `artefakt-konsistenz-pruefer`
- wenn Zeichnung und Prozessdefinition fachlich auseinanderlaufen
- wenn ein Beschreibungs-PDF Informationen enthaelt, die in der Quelle fehlen
- wenn Trigger, Input, Output, Rolle, Ende, Gateway, Ausnahme, System oder
  Datenobjekt in einem abgeleiteten Artefakt fehlt oder falsch wirkt
- bevor eine Korrektur direkt in XML, Layout, PDF oder ZIP vorgenommen wird

## Rueckfuehrungsregeln

| Befund | Richtige Ursprungsebene | Nachgelagerte Pflicht |
|---|---|---|
| Prozess fehlt oder Prozessgrenze unklar | Inventur / Prozessaufnahme | Prozessdatei und Definition aktualisieren |
| Trigger, Input, Output, Rolle, Ende oder Ausnahme fehlt | Prozessaufnahme / Prozessdefinition | Regeln, BPMN und PDFs neu pruefen |
| Gateway-Frage, Pfadbedingung oder Entscheidung unklar | Regeldatei und Prozessdefinition | BPMN-MD, XML und Zeichnung neu erzeugen |
| Regel-ID fehlt oder ist Platzhalter | Regeldatei | BPMN-Erzeugung sperren bis Mindestregel vorhanden |
| Lane zeigt falsche Rolle oder System als falschen Akteur | Prozessdefinition / BPMN-MD | Modell-XML und Layout-XML neu erzeugen |
| Sequenz, Start, Ende oder Aktivitaet fachlich falsch | Prozessdefinition / BPMN-MD | Modell-XML, Layout-XML, PDFs neu erzeugen |
| BPMN-XML technisch ungueltig | BPMN-MD oder Erzeugungsskript | XML neu erzeugen und validieren |
| Linien, Pfeile, Seitenwirkung oder Lesbarkeit schlecht | Layout-XML / Optik | Zeichnungs-PDF neu rendern |
| Beschreibung schwer verstaendlich | Prozessdefinition, Begriffsklaerung oder Beschreibungsgenerator | Beschreibungs-PDF neu erzeugen |
| Interner Begriff nicht erklaert | Prozessdefinition / Glossar / Beschreibungsgenerator | Beschreibungs-PDF neu erzeugen |
| Status oder Paketinhalt falsch | Statusdatei / Bericht / ZIP-Erzeugung | Artefakt-Konsistenz pruefen |

## Harte Sperren

Eine Korrektur darf nicht nur in einem abgeleiteten Artefakt erfolgen, wenn:

- die Prozessdefinition die Information nicht enthaelt
- eine fachliche Regel fehlt oder unklar ist
- ein Gateway fachlich falsch oder nicht entscheidbar ist
- Trigger, Input oder Output nur im PDF steht, aber nicht in der Quelle
- eine Zeichnung durch Layoutanpassung eine andere fachliche Reihenfolge zeigt
- offene Fragen als geklaert erscheinen wuerden

In diesen Faellen ist zuerst die Ursprungsebene zu korrigieren. Fehlende
Informationen duerfen nicht erfunden werden.

## Vorgehen

1. Befund erfassen:
   - Quelle des Befunds
   - betroffene Prozess-ID
   - betroffenes Artefakt
   - sichtbares Problem
2. Artefaktkette bestimmen:
   - Inventurdatei
   - Prozessdefinition
   - Regeldatei
   - Modell-XML
   - Layout-XML
   - Zeichnungs-PDF
   - Beschreibungs-PDF
   - Statusbericht / ZIP
3. Ursache einordnen:
   - fachlicher Inhalt
   - Regel / Entscheidung
   - BPMN-Modell
   - Layout / Optik
   - Beschreibung / Verstaendlichkeit
   - Status / Paket
4. Richtige Ursprungsebene festlegen.
5. Korrekturpfad festlegen:
   - welche Quelle wird geaendert
   - welche nachgelagerten Artefakte muessen neu erzeugt werden
   - welche Pruefungen muessen erneut laufen
6. Wenn Informationen fehlen:
   - keine Korrektur erfinden
   - offene Frage dokumentieren
   - naechste Klaerfrage benennen

## Ausgabeformat

```markdown
# BPMN-Rueckfuehrungspruefung <Prozess-ID>

## Ergebnis
- Status: rueckfuehrung_erforderlich | direkt_korrigierbar | blockiert
- Ursachebene: <Inventur | Prozessaufnahme | Prozessdefinition | Regeldatei | BPMN-MD | Modell-XML | Layout-XML | Beschreibung | Status/ZIP>
- Kurzbefund: ...

## Befunde
| Nr. | Fundstelle | Problem | Ursachebene | Korrektur |
|---:|---|---|---|---|

## Nicht direkt in abgeleiteten Artefakten korrigieren
- ...

## Erforderliche Neuerzeugung
- Modell-XML: ja/nein
- Layout-XML: ja/nein
- Zeichnungs-PDF: ja/nein
- Beschreibungs-PDF: ja/nein
- ZIP/Paket: ja/nein

## Offene Fragen
- ...
```

## Zusammenspiel

- Vor BPMN-Erzeugung: fehlende Inhalte an Prozessaufnahme oder Regeln
  zurueckfuehren.
- Nach Optikpruefung: reine Darstellungsprobleme in Layout-XML korrigieren.
- Nach externer Bewertung: jeden Befund zuerst rueckfuehren, dann erst
  korrigieren.
- Nach Korrektur: nachgelagerte Artefakte neu erzeugen und
  `artefakt-konsistenz-pruefer` anwenden.
