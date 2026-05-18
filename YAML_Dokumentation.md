# YAML - Ausführliche Dokumentation

## 📌 Grundlagen

**YAML** steht für "YAML Ain't Markup Language" (rekursives Akronym) oder ursprünglich "Yet Another Markup Language".

### Hauptmerkmale
- Menschenfreundliche Datenserialisieriungssprache
- Verwendet Einrückungen zur Strukturierung
- Keine öffnenden/schließenden Tags erforderlich
- Superset von JSON (jedes JSON ist gültiges YAML)
- Dateiendung: `.yaml` oder `.yml`

## 🎯 Syntax und Formatierung

### 1. Grundlegende Syntax

#### Dokumentstruktur
```yaml
---
# Dokumentbeginn (optional)
schlüssel: wert
---
# Neues Dokument
weiterer_schlüssel: weiterer_wert
...
# Dokumentende (optional)
```

#### Kommentare
```yaml
# Dies ist ein Zeilenkommentar
schlüssel: wert  # Inline-Kommentar

# Mehrzeilige Kommentare werden durch
# mehrere einzelne Kommentarzeilen erstellt
```

### 2. Einrückung und Strukturierung

```yaml
# Einrückung mit Leerzeichen (KEINE Tabs!)
# Standard: 2 Leerzeichen pro Ebene
parent:
  child1: wert1
  child2: wert2
  nested:
    deep_child: wert3
```

**Wichtige Regeln:**
- Nur Leerzeichen, niemals Tabs
- Konsistente Einrückungstiefe (üblicherweise 2 oder 4 Leerzeichen)
- Geschwisterelemente müssen gleich eingerückt sein

### 3. Schlüssel-Wert-Paare

```yaml
# Einfache Notation
einfacher_schlüssel: einfacher Wert

# Explizite Notation
? komplexer_schlüssel
: komplexer_wert

# Mehrzeilige Schlüssel
? |
  Dies ist ein
  mehrzeiliger Schlüssel
: Wert

# Leerzeichen in Schlüsseln
"Schlüssel mit Leerzeichen": Wert
```

## 📊 Datentypen

### 1. Skalare Datentypen

#### String (Zeichenketten)
```yaml
# Unquoted Strings
einfacher_string: Hello World
mit_sonderzeichen: Hallo! Wie geht's?

# Single Quoted Strings (literal)
single_quoted: 'Hier werden ''Apostrophe'' escaped'
keine_interpretation: '${variable} wird nicht ersetzt'

# Double Quoted Strings (escaped)
double_quoted: "Zeile 1\nZeile 2"
mit_tabs: "Tab\thier"
unicode: "Unicode: \u00A9 \u2665"

# Mehrzeilige Strings - Literal (|)
literal_block: |
  Exakt diese Formatierung
  wird beibehalten.
  Neue Zeilen bleiben erhalten.
  
  Auch leere Zeilen.

# Mehrzeilige Strings - Folded (>)
folded_block: >
  Dieser Text wird
  zu einer einzigen
  Zeile zusammengefügt.
  
  Außer bei doppelten Leerzeilen.

# Block Chomping
strip_final_newlines: |-
  Entfernt abschließende Zeilenumbrüche
  
keep_final_newlines: |+
  Behält abschließende Zeilenumbrüche
  
  
default_clip: |
  Behält einen abschließenden Zeilenumbruch
```

#### Zahlen (Numbers)
```yaml
# Integer
ganzzahl: 42
positiv: +17
negativ: -273
oktal: 0o755
hexadezimal: 0xFF
binär: 0b1010

# Float (Gleitkommazahl)
gleitkomma: 3.14
wissenschaftlich: 1.23e+3
negativ_exponential: -4.56e-7
mit_unterstrich: 1_000_000.5

# Spezielle numerische Werte
unendlich: .inf
minus_unendlich: -.inf
nicht_eine_zahl: .nan
```

#### Boolean (Wahrheitswerte)
```yaml
# True Varianten
wahr1: true
wahr2: True
wahr3: TRUE
wahr4: yes
wahr5: Yes
wahr6: YES
wahr7: on
wahr8: On
wahr9: ON

# False Varianten
falsch1: false
falsch2: False
falsch3: FALSE
falsch4: no
falsch5: No
falsch6: NO
falsch7: off
falsch8: Off
falsch9: OFF
```

#### Null-Werte
```yaml
# Null Varianten
null_wert1: null
null_wert2: Null
null_wert3: NULL
null_wert4: ~
null_wert5:
leer_wert:  # auch null
```

#### Datum und Zeit
```yaml
# ISO 8601 Format
datum: 2026-05-18
zeitstempel: 2026-05-18T14:30:00
zeitstempel_mit_zone: 2026-05-18T14:30:00+02:00
zeitstempel_utc: 2026-05-18T12:30:00Z
nur_zeit: 14:30:00
```

### 2. Collections (Sammlungen)

#### Sequenzen / Listen / Arrays
```yaml
# Block-Style (mit Bindestrichen)
fruechte:
  - Apfel
  - Banane
  - Orange

# Flow-Style (JSON-ähnlich)
zahlen: [1, 2, 3, 4, 5]

# Verschachtelte Listen
matrix:
  - [1, 0, 0]
  - [0, 1, 0]
  - [0, 0, 1]

# Gemischte Listen
gemischt:
  - string_wert
  - 42
  - true
  - null
  - unterarray: [a, b, c]

# Leere Liste
leer_liste: []
# oder
auch_leer: 
```

#### Mappings / Dictionaries / Objekte
```yaml
# Block-Style
person:
  name: Max Mustermann
  alter: 30
  stadt: Berlin

# Flow-Style
koordinaten: {x: 10, y: 20, z: 30}

# Verschachtelte Mappings
unternehmen:
  name: Beispiel GmbH
  adresse:
    strasse: Hauptstraße 123
    plz: 10115
    stadt: Berlin
  mitarbeiter:
    - name: Anna
      position: CEO
    - name: Bob
      position: CTO

# Leeres Mapping
leer_map: {}
```

### 3. Komplexe Datentypen

#### Sets (Mengen)
```yaml
# Mit !!set Tag
farben_menge: !!set
  ? rot
  ? grün
  ? blau
  
# Flow-Style
zahlen_set: !!set {1, 2, 3, 4, 5}
```

#### Ordered Mappings
```yaml
# Behält Reihenfolge bei
reihenfolge: !!omap
  - eins: 1
  - zwei: 2
  - drei: 3
```

#### Paare
```yaml
# Tuple-ähnliche Strukturen
koordinaten_liste: !!pairs
  - x: 100
  - y: 200
  - x: 300
  - y: 400
```

## 🔧 Erweiterte Features

### 1. Anker und Aliase (Referenzen)

```yaml
# Definition eines Ankers mit &
standard_konfiguration: &defaults
  timeout: 30
  retries: 3
  debug: false

# Verwendung eines Alias mit *
entwicklung:
  <<: *defaults  # Merge
  debug: true    # Override

produktion:
  <<: *defaults
  timeout: 60

# Mehrfache Referenzen
datenbank: &db
  host: localhost
  port: 5432

primäre_db: *db
backup_db: *db
```

### 2. Tags (Typangaben)

```yaml
# Explizite Typen
explicit_string: !!str 123
explicit_integer: !!int "456"
explicit_float: !!float "3.14"
explicit_boolean: !!bool "yes"

# Binärdaten
binaer_data: !!binary |
  R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7

# Python-spezifische Tags (PyYAML)
python_tuple: !!python/tuple [1, 2, 3]
python_complex: !!python/complex 3+4j

# Benutzerdefinierte Tags
!custom_type
  feld1: wert1
  feld2: wert2
```

### 3. Dokumente und Streams

```yaml
---
# Erstes Dokument
dokument: 1
daten: [a, b, c]
---
# Zweites Dokument
dokument: 2
daten: [d, e, f]
---
# Drittes Dokument
dokument: 3
daten: [g, h, i]
...
```

### 4. Spezielle Notationen

```yaml
# Multiline Keys
? - schlüssel
  - als
  - liste
: wert_für_liste_als_schlüssel

# Komplexe Mappings
? {name: Alice, alter: 30}
: {rolle: Admin, abteilung: IT}

# Directives
%YAML 1.2
%TAG ! tag:example.com,2000:
---
daten: wert
```

## 📏 Formatierungsregeln und Best Practices

### Einrückung
```yaml
# ✅ Korrekt: Konsistente 2-Leerzeichen-Einrückung
ebene1:
  ebene2:
    ebene3: wert

# ❌ Falsch: Gemischte Einrückung
ebene1:
   ebene2:  # 3 Leerzeichen
  ebene3: wert  # 2 Leerzeichen
```

### Listen-Formatierung
```yaml
# ✅ Korrekt: Eingerückte Liste
einkaufsliste:
  - Milch
  - Brot
  - Eier

# ✅ Auch korrekt: Inline für kurze Listen
kurz: [a, b, c]

# ❌ Falsch: Nicht eingerückt
einkaufsliste:
- Milch
- Brot
```

### Anführungszeichen
```yaml
# ✅ Ohne Anführungszeichen wenn möglich
name: Max Mustermann

# ✅ Mit Anführungszeichen bei Sonderzeichen
special: "Text mit: Doppelpunkt"
special2: 'Text mit "Quotes"'

# ❌ Unnötige Anführungszeichen
ueberflüssig: "einfacher_text"
```

### Kommentare
```yaml
# ✅ Aussagekräftige Kommentare
# Konfiguration für Produktionsumgebung
database:
  host: prod.example.com  # Hauptdatenbank
  
# ❌ Überflüssige Kommentare
name: Hans  # Name ist Hans
```

## ⚠️ Häufige Fehler und Fallstricke

### 1. Tabs statt Leerzeichen
```yaml
# ❌ FALSCH - verwendet Tabs
person:
→   name: Max  # Tab-Zeichen
```

### 2. Fehlende Leerzeichen nach Doppelpunkt
```yaml
# ❌ FALSCH
name:Max

# ✅ RICHTIG
name: Max
```

### 3. Unerwartete Typkonvertierung
```yaml
# Wird als Boolean interpretiert
norwegisch: no  # false!

# Lösung: Anführungszeichen
norwegisch: "no"  # String
```

### 4. Mehrdeutige Werte
```yaml
# Wird als String interpretiert
version: 3.10  # "3.10"

# Für Zahl explizit machen
version: !!float 3.10
```

### 5. Spezialzeichen in Schlüsseln
```yaml
# ❌ FALSCH
status@work: aktiv

# ✅ RICHTIG
"status@work": aktiv
```

## 🔍 YAML Versionen

### YAML 1.1
- Boolean: yes/no, on/off, true/false
- Oktalzahlen mit führender 0
- Ältere Tag-Syntax

### YAML 1.2 (aktuell)
- Boolean nur: true/false
- Oktalzahlen: 0o prefix
- JSON-kompatibel
- Klarere Spezifikation

## 📚 Zusammenfassung der Datentypen

| Kategorie | Typen | Beispiele |
|-----------|-------|-----------|
| **Skalare** | String, Integer, Float, Boolean, Null, Timestamp | `"text"`, `42`, `3.14`, `true`, `null`, `2026-05-18` |
| **Collections** | Sequence, Mapping | `[1,2,3]`, `{a: 1, b: 2}` |
| **Spezial** | Set, Ordered Map, Pairs, Binary | `!!set`, `!!omap`, `!!pairs`, `!!binary` |

## 🎓 Verwendungsempfehlungen

**YAML eignet sich besonders für:**
- Konfigurationsdateien (Docker, Kubernetes, CI/CD)
- Menschenlesbare Datenformate
- Komplexe hierarchische Strukturen
- Entwickler-freundliche Dokumentation

**YAML ist weniger geeignet für:**
- Performance-kritische Anwendungen
- Sehr große Datenmengen
- Maschinenübergreifende APIs (JSON bevorzugen)
- Wenn strikte Validierung erforderlich ist

---

[← Zurück zur Übersicht](README.md) | [Weiter zu JSON →](JSON_Dokumentation.md)
