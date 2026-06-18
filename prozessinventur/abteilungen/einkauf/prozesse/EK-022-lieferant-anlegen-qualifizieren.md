---
id: EK-022
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Neuen Lieferanten qualifizieren und anlegen
status: beschrieben
vollstaendigkeit_pct: 92
owner_rolle: Einkauf
letzte_aktualisierung: 2026-06-09
---

# Neuen Lieferanten qualifizieren und anlegen

## Kurzbild
- Zweck / Ergebnis: Ein neuer Lieferant wird geprÃ¼ft, ggf. qualifiziert und in Navision angelegt, bevor die erste Bestellung ausgelÃ¶st wird
- In Scope: Gespraech mit Lieferant, Zertifizierungspruefung, Anlage/Pflege lieferantenbezogener Stammdaten und Konditionen in Navision; FIBU pflegt offensichtliche Informationen, Einkauf bleibt verantwortlich
- Out of Scope: Fertigungslieferanten (deren Qualifikation lÃ¤uft indirekt Ã¼ber Teilefreigabe â†’ EK-013); Aufnahme in Matrix (â†’ EK-014); erste Bestellung (â†’ EK-006)

## Einordnung
- Abteilung: Einkauf (fachliche Verantwortung), FIBU (operative Pflege offensichtlicher Lieferanteninformationen)
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock
- Vorprozess(e): Lieferantenbesuch oder Marktrecherche (â†’ EK-018)
- Folgeprozess(e): EK-014 Hersteller-Lieferantenmatrix pflegen
- Trigger: Neuer Lieferant soll erstmals beliefern

## Input
- Input 1: Lieferantendaten (Name, Adresse, Kontakt)
- Input 2: Zertifizierungsnachweis (z. B. ISO)
- Input 3: Stammdaten- und Konditionsdaten; offensichtliche Lieferanteninformationen werden durch FIBU gepflegt, fachliche Verantwortung liegt beim Einkauf

## Output
- Output 1: Lieferant in Navision angelegt (durch Verwaltung)
- Output 2: Qualifikation informell bestÃ¤tigt (nicht dokumentiert)
- Output 3: Lieferantenstamm / Konditionsdaten gepflegt; FIBU-Pflege ist operative Unterstuetzung, Einkauf bleibt fachlicher Owner
- Output 4: Nachgetragene kritische Konditionsdaten sind in Folgeprozessen sichtbar, z. B. Mindestbestellwert direkt auf der Bestellung

## Rollen
- Hauptrolle / Owner: Einkauf
- Ausfuehrende Rolle: FIBU fuer offensichtliche Lieferanteninformationen
- Beteiligte Rollen: Lieferant, ggf. Verwaltung
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision â€“ Lieferantenstamm
- Wichtige Datenobjekte / Felder: Lieferantenname, Adresse, Zahlungsbedingungen, Mailadresse, Waehrung, Incoterms, Feld "Sperre" auf der Kreditorenkarte, Mindestbestellwert, Frachtkosten, weitere Konditionsdaten; FIBU pflegt die offensichtlichen Informationen, Einkauf verantwortet die fachliche Richtigkeit

## Wesentliche Schritte
1. EinkÃ¤ufer entscheidet, dass ein neuer Lieferant sinnvoll ist
2. ISO 9001-Zertifizierung des Lieferanten prÃ¼fen
3. FIBU pflegt offensichtliche Lieferanteninformationen in Navision
3a. Einkauf verantwortet die fachliche Richtigkeit und Einkaufsverwendbarkeit des Lieferantenstamms
4. Einkauf nimmt Lieferanten in Hersteller-Lieferantenmatrix auf (â†’ EK-014)
5. Erste Bestellung kann ausgelÃ¶st werden (â†’ EK-006)

## Entscheidungen und Regeln
- Entscheidung: EinkÃ¤ufer â€” ist der neue Lieferant sinnvoll?
- Regel: ISO 9001-Zertifizierung wird geprÃ¼ft; kein hartes Ausschlusskriterium â€” EinkÃ¤ufer entscheidet bei fehlender Zertifizierung, ob der Lieferant trotzdem genutzt wird
- Regel / Abgrenzung: FIBU pflegt die offensichtlichen Informationen im Lieferantenstamm. Einkauf ist verantwortlich fuer den Lieferanten und die fachliche Nutzbarkeit der Daten.
- ERP-kritische Regel: Zahlungsbedingungen, Waehrung, Incoterms, Lieferantensperre, Bestell-Mailadresse, Mindestbestellwert und Frachtkosten koennen bei falscher Pflege kritisch werden. Details gehoeren spaeter in die Regeldokumentation.
- Kontrolllogik: Kontrolle erfolgt laufend im Tagesgeschaeft bei Anlage von Bestellungen. Zahlungsbedingungen, Lieferbedingungen und Frachtkosten werden beobachtet und bei Bedarf mit dem Lieferanten verhandelt. Wenn auffaellt, dass ein Lieferant z. B. einen Mindestbestellwert hat, wird dieser im Lieferantenstamm nachgetragen und ist anschliessend direkt auf der Bestellung sichtbar.
- Fokusregel: Die 10 groessten Lieferanten werden staendig beobachtet; Grundlage ist eine jederzeit aufrufbare Lieferantenuebersicht, in der die Umsaetze des Jahres sichtbar sind. Bei diesen Lieferanten sind Konditionen, Lieferverhalten und Auffaelligkeiten besonders im Blick.
- Dokumentation: Konkrete Beobachtungen, Verhandlungen oder Massnahmen zu Top-10-Lieferanten werden nicht separat dokumentiert.
- Lieferantensperre: Auf der Kreditorenkarte gibt es ein Feld "Sperre". Eine Sperre kommt selten vor, wenn notwendig. Gruende koennen Unzuverlaessigkeit, mehrfach schlechte Qualitaet, Konflikte ohne Einigung, eine schlechte Lieferantenbewertung oder dauerhaft ausbleibende Angebotsabgabe nach Angebots-Anmahnungen sein. Bei dauerhaft ausbleibender Angebotsabgabe nach EK-011 entscheidet der Einkauf alleine; konkret einer der Einkaeufer.

## Varianten, Ausnahmen und FehlerfÃ¤lle
- Variante A: HÃ¤ndler / Distributor â†’ Qualifikation durch Einkauf (dieser Prozess)
- Variante B: Fertigungslieferant â†’ Qualifikation indirekt Ã¼ber Entwicklung via Teilefreigabe; kein separater Einkaufsprozess
- Variante: Kein ISO 9001 â†’ EinkÃ¤ufer entscheidet, ob Lieferant trotzdem genutzt wird (kein hartes Ausschlusskriterium)
- Variante Stammdatenpflege: FIBU pflegt offensichtliche Informationen; Einkauf bleibt verantwortlich. Kritisch ist nicht die reine Eingabe, sondern wer die fachliche Richtigkeit sicherstellt.
- Variante Korrektur: Kritische Konditionsdaten koennen nachtraeglich gepflegt werden, wenn sie im Bestellprozess oder durch Lieferantenrueckmeldung auffallen.
- Variante Nachverhandlung: Zahlungsbedingungen, Lieferbedingungen und Frachtkosten koennen bei Anlage von Bestellungen auffallen und werden dann mit dem Lieferanten verhandelt.
- Variante Lieferantensperre: Bei Unzuverlaessigkeit, mehrfach schlechter Qualitaet, Konflikten ohne Einigung, als Konsequenz einer schlechten Lieferantenbewertung oder bei dauerhaft ausbleibender Angebotsabgabe nach EK-011 kann der Lieferant ueber das Feld "Sperre" auf der Kreditorenkarte gesperrt werden.

## Offene Fragen
- Frage 1 (geklÃ¤rt 2026-05-14): Pflichtkriterium ist ISO 9001; Entscheidung liegt beim EinkÃ¤ufer
- Frage 2 (offen): Wie wird die ISO-Zertifizierung geprÃ¼ft â€” Zertifikat anfordern, Online-Check?
- Frage 3 (geklÃ¤rt 2026-05-14): Kein ISO 9001 â†’ kein hartes Ausschlusskriterium; EinkÃ¤ufer entscheidet
- Frage 4 (geklaert 2026-06-09): FIBU pflegt die offensichtlichen Informationen; der Einkauf ist verantwortlich.
- Frage 5 (geklaert 2026-06-09): Zahlungsbedingungen, Waehrung, Incoterms, Lieferantensperre, Bestell-Mailadresse, Mindestbestellwert und Frachtkosten koennen kritisch sein, wenn sie falsch gepflegt sind.
- Frage 6 (geklaert 2026-06-09): Kontrolle/Rueckmeldung erfolgt reaktiv. Wenn auffaellt, dass ein Lieferant z. B. einen Mindestbestellwert hat, wird dieser eingetragen; danach ist er direkt auf der Bestellung sichtbar.
- Frage 7 (geklaert 2026-06-09): Bei Anlage von Bestellungen werden Zahlungsbedingungen, Lieferbedingungen und Frachtkosten laufend beobachtet und mit dem Lieferanten verhandelt.
- Frage 8 (teilweise geklaert 2026-06-09): Die 10 groessten Lieferanten werden staendig beobachtet; eine allgemeine periodische Pruefung fuer alle Lieferanten ist noch nicht bestaetigt.
- Frage 9 (geklaert 2026-06-09): Die 10 groessten Lieferanten werden ueber eine jederzeit aufrufbare Lieferantenuebersicht mit Jahresumsaetzen bestimmt.
- Frage 10 (geklaert 2026-06-09): Konkrete Beobachtungen, Verhandlungen oder Massnahmen zu Top-10-Lieferanten werden nicht separat dokumentiert.
- Frage 11 (ergaenzt 2026-06-16): Lieferantensperren passieren selten, wenn notwendig. Gruende: Unzuverlaessigkeit, mehrfach schlechte Qualitaet, Konflikte ohne Einigung, schlechte Lieferantenbewertung oder dauerhaft ausbleibende Angebotsabgabe nach EK-011. Bei dauerhaft ausbleibender Angebotsabgabe nach EK-011 entscheidet der Einkauf alleine; konkret einer der Einkaeufer. Umsetzung ueber Feld "Sperre" auf der Kreditorenkarte.

## Validierung
- Letzte BestÃ¤tigung durch: Thomas (Einkaufsleiter)
- BestÃ¤tigt am: 2026-05-09
- Statusbegruendung: Prozess existiert; FIBU pflegt offensichtliche Lieferanteninformationen, Einkauf bleibt verantwortlich; mehrere Konditions-/Stammdatenfelder sind als ERP-kritisch bei falscher Pflege benannt; laufende Kontrolle bei Bestellanlage, reaktive Korrektur anhand Mindestbestellwert, staendige Beobachtung der 10 groessten Lieferanten und seltene Lieferantensperre bestaetigt
- Naechster Vertiefungsschritt: Klaeren, ob es eine allgemeine periodische Pruefung fuer weitere Lieferanten gibt
