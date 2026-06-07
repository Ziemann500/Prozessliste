# -*- coding: utf-8 -*-

# --- generate_pdf.py ---
with open(r'C:\Users\ziema\prozessliste\generate_pdf.py', encoding='utf-8') as fh:
    f = fh.read()
f = f.replace('25 Prozesse identifiziert', '25 Prozesse identifiziert')  # idempotent guard
f = f.replace('22 Prozesse identifiziert', '25 Prozesse identifiziert')
f = f.replace(
    '    ("EK-021", "Bestelländerung durchführen",                        "beschrieben", "Bestellung / Freigabe"),',
    '    ("EK-021", "Liefertermin vorziehen",                              "beschrieben", "Bestelländerung & Steuerung"),'
)
old = '    ("EK-022", "Neuen Lieferanten qualifizieren und anlegen",        "kandidat",    "Stammdaten"),\n]'
new = ('    ("EK-022", "Neuen Lieferanten qualifizieren und anlegen",        "kandidat",    "Stammdaten"),\n'
       '    ("EK-023", "Teillieferung vorab abrufen",                        "kandidat",    "Bestelländerung & Steuerung"),\n'
       '    ("EK-024", "Bestellposition stornieren",                         "kandidat",    "Bestelländerung & Steuerung"),\n'
       '    ("EK-025", "Bestellmenge erhöhen",                               "kandidat",    "Bestelländerung & Steuerung"),\n'
       ']')
f = f.replace(old, new)
with open(r'C:\Users\ziema\prozessliste\generate_pdf.py', 'w', encoding='utf-8') as fh:
    fh.write(f)
print('generate_pdf.py ok')

# --- generate_level_pdf.py ---
with open(r'C:\Users\ziema\prozessliste\generate_level_pdf.py', encoding='utf-8') as fh:
    f = fh.read()
f = f.replace('22 Teilprozesse (L3)', '25 Teilprozesse (L3)')
f = f.replace('Paragraph("22", sty(8))', 'Paragraph("25", sty(8))')
f = f.replace('Paragraph("10",sty(8)), Paragraph("12"', 'Paragraph("13",sty(8)), Paragraph("12"')
old = ('        ("EK-021", "Bestelländerung durchführen",                   "beschrieben"),\n'
       '    ]),')
new = ('        ("EK-021", "Liefertermin vorziehen",                        "beschrieben"),\n'
       '        ("EK-023", "Teillieferung vorab abrufen",                   "kandidat"),\n'
       '        ("EK-024", "Bestellposition stornieren",                    "kandidat"),\n'
       '        ("EK-025", "Bestellmenge erhöhen",                          "kandidat"),\n'
       '    ]),')
f = f.replace(old, new)
# Add new L2 group before Reklamationen
old2 = ('    ("Reklamationen & Sonderfälle", [\n'
        '        ("EK-016", "Reklamation bearbeiten",')
new2 = ('    ("Bestelländerung & Steuerung", [\n'
        '        ("EK-021", "Liefertermin vorziehen",                        "beschrieben"),\n'
        '        ("EK-023", "Teillieferung vorab abrufen",                   "kandidat"),\n'
        '        ("EK-024", "Bestellposition stornieren",                    "kandidat"),\n'
        '        ("EK-025", "Bestellmenge erhöhen",                          "kandidat"),\n'
        '    ]),\n'
        '    ("Reklamationen & Sonderfälle", [\n'
        '        ("EK-016", "Reklamation bearbeiten",')
# Only add if not already there
if 'Bestelländerung & Steuerung' not in f:
    f = f.replace(old2, new2)
f = f.replace('4 Hauptprozesse (L2)', '5 Hauptprozesse (L2)')
# Remove EK-021 from Beschaffungsfluss since it moved
old3 = ('        ("EK-021", "Liefertermin vorziehen",                        "beschrieben"),\n'
        '        ("EK-023", "Teillieferung vorab abrufen",                   "kandidat"),\n'
        '        ("EK-024", "Bestellposition stornieren",                    "kandidat"),\n'
        '        ("EK-025", "Bestellmenge erhöhen",                          "kandidat"),\n'
        '    ]),\n'
        '    ("Terminverfolgung & Engpass",')
new3 = ('    ]),\n'
        '    ("Terminverfolgung & Engpass",')
# Only fix Beschaffungsfluss block if it has EK-021 duplicated
if f.count('("EK-021", "Liefertermin vorziehen"') > 1:
    # Remove from Beschaffungsfluss
    old_bf = ('        ("EK-021", "Liefertermin vorziehen",                        "beschrieben"),\n'
              '        ("EK-023", "Teillieferung vorab abrufen",                   "kandidat"),\n'
              '        ("EK-024", "Bestellposition stornieren",                    "kandidat"),\n'
              '        ("EK-025", "Bestellmenge erhöhen",                          "kandidat"),\n'
              '    ]),\n'
              '    ("Terminverfolgung & Engpass",')
    new_bf = ('    ]),\n'
              '    ("Terminverfolgung & Engpass",')
    f = f.replace(old_bf, new_bf, 1)
with open(r'C:\Users\ziema\prozessliste\generate_level_pdf.py', 'w', encoding='utf-8') as fh:
    fh.write(f)
print('generate_level_pdf.py ok')

# --- generate_landscape_pdf.py ---
with open(r'C:\Users\ziema\prozessliste\generate_landscape_pdf.py', encoding='utf-8') as fh:
    f = fh.read()
old = ('    ("EK-021", "Bestell-änderung",  "beschrieben"),\n'
       ']')
new = ('    ("EK-021", "Termin vorziehen",  "beschrieben"),\n'
       '    ("EK-023", "Teillieferung",      "kandidat"),\n'
       '    ("EK-024", "Storno",              "kandidat"),\n'
       '    ("EK-025", "Mengenerhöhung",     "kandidat"),\n'
       ']')
f = f.replace(old, new)
with open(r'C:\Users\ziema\prozessliste\generate_landscape_pdf.py', 'w', encoding='utf-8') as fh:
    fh.write(f)
print('generate_landscape_pdf.py ok')

# --- generate_l2_pdf.py ---
with open(r'C:\Users\ziema\prozessliste\generate_l2_pdf.py', encoding='utf-8') as fh:
    f = fh.read()
# Remove EK-021 from Beschaffungsfluss
f = f.replace(
    '        ("EK-021", "Bestelländerung durchführen",                   "beschrieben"),\n',
    ''
)
# Add new L2 group before Reklamationen
old_r = '    ("Reklamationen & Sonderfälle",'
new_r = ('    ("Bestelländerung & Steuerung",\n'
         '     "L2 · Hauptprozess",\n'
         '     colors.HexColor("#D5DBDB"), colors.HexColor("#2E4053"),\n'
         '     [("EK-021", "Liefertermin vorziehen",       "beschrieben"),\n'
         '      ("EK-023", "Teillieferung vorab abrufen",  "kandidat"),\n'
         '      ("EK-024", "Bestellposition stornieren",   "kandidat"),\n'
         '      ("EK-025", "Bestellmenge erhöhen",         "kandidat")]),\n'
         '    ("Reklamationen & Sonderfälle",')
if 'Bestelländerung & Steuerung' not in f:
    f = f.replace(old_r, new_r, 1)
f = f.replace('5 Hauptprozesse', '5 Hauptprozesse')  # guard
f = f.replace('4 Hauptprozesse', '5 Hauptprozesse')
f = f.replace('22 Teilprozesse', '25 Teilprozesse')
f = f.replace('20 Teilprozesse', '25 Teilprozesse')
with open(r'C:\Users\ziema\prozessliste\generate_l2_pdf.py', 'w', encoding='utf-8') as fh:
    fh.write(f)
print('generate_l2_pdf.py ok')

print('Alle Skripte aktualisiert.')
