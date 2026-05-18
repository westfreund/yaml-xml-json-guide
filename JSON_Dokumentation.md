# JSON - Ausführliche Dokumentation

## 📌 Grundlagen

**JSON** steht für "JavaScript Object Notation".

### Hauptmerkmale
- Leichtgewichtiges Datenaustauschformat
- Sprachunabhängig, aber JavaScript-basiert
- Text-basiert und menschenlesbar
- Strikte Syntax
- Dateiendung: `.json`
- MIME-Type: `application/json`

## 🎯 Syntax und Formatierung

### 1. Grundlegende Syntax

#### Dokumentstruktur
```json
{
  "root": "Ein JSON-Dokument hat immer ein Root-Element",
  "typ": "Object oder Array"
}
```

**Wichtige Regeln:**
- JSON-Dokument muss ein Object `{}` oder Array `[]` sein
- Kein "nackter" primitiver Wert als Root (außer in manchen Parsern)
- UTF-8 Encoding empfohlen
- Keine Kommentare erlaubt (offiziell)

#### Keine Kommentare
```json
{
  "hinweis": "JSON unterstützt KEINE Kommentare",
  "_comment": "Workaround: Verwenden Sie Schlüssel mit Unterstrich",
  "//": "Oder Schlüssel die wie Kommentare aussehen"
}
```

### 2. Whitespace und Formatierung

```json
{
  "kompakt": {"ohne": "leerzeichen", "möglich": true},
  "lesbar": {
    "mit": "einrückung",
    "besser": "zu lesen"
  }
}
```

**Whitespace-Regeln:**
- Leerzeichen, Tabs, Zeilenumbrüche zwischen Tokens erlaubt
- Keine Bedeutung für Parsing
- Nur für menschliche Lesbarkeit
- Minification möglich (alle Whitespaces entfernen)

### 3. Schlüssel-Wert-Paare

```json
{
  "schlüssel": "muss immer in doppelten Anführungszeichen",
  "zahlen_als_werte": 42,
  "strings_als_werte": "auch in doppelten Anführungszeichen",
  "keine_trailing_commas": "beachten Sie das letzte Element"
}
```

**Wichtige Regeln:**
- Schlüssel MUSS String in doppelten Anführungszeichen sein
- Keine einfachen Anführungszeichen erlaubt
- Keine trailing commas nach letztem Element
- Duplikate-Schlüssel sind technisch erlaubt, aber vermeiden!

## 📊 Datentypen

### 1. Primitive Datentypen

#### String (Zeichenketten)
```json
{
  "einfacher_string": "Hello World",
  "mit_unicode": "Spezialzeichen: äöü ñ 日本語",
  "escaped_zeichen": "Zeile 1\nZeile 2\tTab",
  "anführungszeichen": "Er sagte: \"Hallo\"",
  "backslash": "Pfad: C:\\Users\\Name",
  "forward_slash": "URL: https://example.com",
  "unicode_escape": "Copyright: \u00A9",
  "unicode_emoji": "Herz: \u2665",
  "surrogate_pairs": "\uD834\uDD1E"
}
```

**Escape-Sequenzen:**
| Sequenz | Bedeutung |
|---------|-----------|
| `\"` | Doppeltes Anführungszeichen |
| `\\` | Backslash |
| `\/` | Forward Slash (optional) |
| `\b` | Backspace |
| `\f` | Form Feed |
| `\n` | Neue Zeile (Line Feed) |
| `\r` | Wagenrücklauf (Carriage Return) |
| `\t` | Tab (horizontal) |
| `\uXXXX` | Unicode-Zeichen (4 Hex-Digits) |

**Nicht erlaubt:**
```json
{
  "single_quotes": 'NICHT ERLAUBT',
  "unescaped_newline": "Zeile 1
  Zeile 2 NICHT ERLAUBT",
  "unescaped_tab": "Tab	hier NICHT ERLAUBT"
}
```

#### Number (Zahlen)
```json
{
  "ganzzahl": 42,
  "negativ": -17,
  "null": 0,
  "dezimal": 3.14,
  "klein": 0.001,
  "groß": 1000000,
  "exponential": 1.23e10,
  "exponential_plus": 1.23e+10,
  "exponential_minus": 4.56e-7,
  "negativ_exponential": -7.89e-12
}
```

**Zahlenformat:**
- Dezimalsystem (keine Oktal- oder Hex-Notation)
- Optional: Vorzeichen `-`
- Ganzzahlteil
- Optional: Dezimalteil mit `.`
- Optional: Exponent mit `e` oder `E`
- Keine führenden Nullen (außer `0.x`)
- Kein explizites `+` Vorzeichen

**Nicht erlaubt:**
```json
{
  "hex": 0xFF,
  "oktal": 0755,
  "binär": 0b1010,
  "führende_null": 0123,
  "plus_vorzeichen": +42,
  "infinity": Infinity,
  "nan": NaN,
  "trailing_punkt": 42.
}
```

**Spezialwerte:**
JSON hat keine eingebauten Spezialwerte für Infinity oder NaN. Diese müssen als Strings oder null repräsentiert werden:
```json
{
  "unendlich_workaround": "Infinity",
  "nan_workaround": null
}
```

#### Boolean (Wahrheitswerte)
```json
{
  "wahr": true,
  "falsch": false
}
```

**Nur diese Schreibweise:**
- Kleinbuchstaben `true` und `false`
- Keine Alternativen wie `True`, `TRUE`, `yes`, `1` etc.

#### Null
```json
{
  "null_wert": null,
  "explizit_leer": null
}
```

**Nur diese Schreibweise:**
- Kleinbuchstaben `null`
- Keine Alternativen wie `Null`, `NULL`, `~`, `undefined`

### 2. Strukturierte Datentypen

#### Array (Liste)
```json
{
  "einfaches_array": [1, 2, 3, 4, 5],
  "gemischte_typen": [1, "zwei", true, null, {"fünf": 5}],
  "verschachtelt": [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
  ],
  "leer": [],
  "ein_element": [42],
  "mit_whitespace": [
    1,
    2,
    3
  ]
}
```

**Array-Regeln:**
- Eckige Klammern `[]`
- Elemente durch Komma getrennt
- Keine trailing comma nach letztem Element
- Kann unterschiedliche Typen enthalten
- Index-basiert (0-basiert in den meisten Sprachen)

#### Object (Assoziatives Array / Dictionary)
```json
{
  "einfaches_objekt": {
    "name": "Max",
    "alter": 30
  },
  "verschachtelt": {
    "person": {
      "name": "Anna",
      "adresse": {
        "strasse": "Hauptstraße 1",
        "stadt": "Berlin"
      }
    }
  },
  "leer": {},
  "mit_arrays": {
    "tags": ["json", "daten", "format"],
    "zahlen": [1, 2, 3]
  }
}
```

**Object-Regeln:**
- Geschweifte Klammern `{}`
- Schlüssel-Wert-Paare mit `:` getrennt
- Paare durch Komma getrennt
- Schlüssel müssen Strings sein (doppelte Anführungszeichen)
- Schlüssel müssen eindeutig sein (Best Practice)
- Keine Reihenfolge garantiert (implementierungsabhängig)
- Keine trailing comma

### 3. Keine weiteren Datentypen

**JSON hat KEINE nativen Typen für:**
- Datum/Zeit (als String repräsentieren)
- Binärdaten (Base64-Encoding als String)
- Reguläre Ausdrücke
- Funktionen
- Undefined
- Spezielle Zahlen (Infinity, NaN)
- Sets
- Maps (außer als Objects)

**Workarounds:**
```json
{
  "datum_als_iso_string": "2026-05-18T14:30:00Z",
  "datum_als_unix_timestamp": 1747574400,
  "binär_als_base64": "SGVsbG8gV29ybGQh",
  "set_als_array": [1, 2, 3, 4, 5],
  "set_als_object": {"1": true, "2": true, "3": true},
  "undefined_als_null": null
}
```

## 🔧 Fortgeschrittene Konzepte

### 1. Verschachtelung und Komplexität

```json
{
  "unternehmen": {
    "name": "TechCorp",
    "gegründet": 2010,
    "mitarbeiter": [
      {
        "id": 1,
        "name": "Alice",
        "position": "CEO",
        "kontakt": {
          "email": "alice@example.com",
          "telefon": "+49 123 456789"
        },
        "projekte": ["Projekt A", "Projekt B"]
      },
      {
        "id": 2,
        "name": "Bob",
        "position": "CTO",
        "kontakt": {
          "email": "bob@example.com",
          "telefon": "+49 123 456790"
        },
        "projekte": ["Projekt C"]
      }
    ],
    "standorte": {
      "hauptsitz": {
        "stadt": "Berlin",
        "mitarbeiteranzahl": 50
      },
      "zweigstelle": {
        "stadt": "München",
        "mitarbeiteranzahl": 20
      }
    }
  }
}
```

### 2. JSON Schema (Validierung)

JSON Schema ist ein Standard zur Beschreibung der Struktur von JSON-Daten:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Person",
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "minLength": 1
    },
    "alter": {
      "type": "integer",
      "minimum": 0,
      "maximum": 150
    },
    "email": {
      "type": "string",
      "format": "email"
    }
  },
  "required": ["name", "alter"]
}
```

### 3. JSON Pointer (Referenzierung)

JSON Pointer (RFC 6901) ermöglicht das Referenzieren von Teilen eines JSON-Dokuments:

```json
{
  "foo": {
    "bar": {
      "baz": "wert"
    },
    "liste": [1, 2, 3]
  }
}
```

Pointer:
- `/foo/bar/baz` → `"wert"`
- `/foo/liste/0` → `1`
- `/foo/liste/2` → `3`

### 4. JSON Patch (Modifikation)

JSON Patch (RFC 6902) beschreibt Änderungen an JSON-Dokumenten:

```json
[
  { "op": "add", "path": "/foo/bar", "value": "neu" },
  { "op": "remove", "path": "/foo/baz" },
  { "op": "replace", "path": "/foo/count", "value": 42 },
  { "op": "move", "from": "/foo/old", "path": "/foo/new" },
  { "op": "copy", "from": "/foo/original", "path": "/foo/kopie" },
  { "op": "test", "path": "/foo/status", "value": "ok" }
]
```

## 📏 Formatierungsregeln und Best Practices

### 1. Einrückung und Lesbarkeit

```json
{
  "empfohlen_2_spaces": {
    "stufe1": {
      "stufe2": {
        "stufe3": "wert"
      }
    }
  },
  "alternative_4_spaces": {
    "auch": {
      "möglich": true
    }
  }
}
```

**Empfohlene Stile:**
- 2 oder 4 Leerzeichen pro Einrückungsebene
- Konsistenz innerhalb eines Projekts
- Öffnende Klammer auf derselben Zeile
- Schließende Klammer auf eigener Zeile

### 2. Schlüsselbenennung

```json
{
  "camelCase": "JavaScript-Konvention",
  "snake_case": "Python-Konvention",
  "kebab-case": "nicht empfohlen (erfordert quotes in JS)",
  "PascalCase": "für Typen/Klassen",
  
  "empfehlung": {
    "konsistent_bleiben": true,
    "sprechende_namen": true,
    "kurz_aber_klar": true
  }
}
```

### 3. Sortierung

```json
{
  "alphabetisch": {
    "aaa": 1,
    "bbb": 2,
    "ccc": 3
  },
  "logisch_gruppiert": {
    "id": 1,
    "name": "Beispiel",
    "beschreibung": "Details",
    "erstellt": "2026-05-18",
    "geändert": "2026-05-18"
  }
}
```

### 4. Große Datenmengen

```json
{
  "pagination": {
    "page": 1,
    "per_page": 100,
    "total": 1000,
    "data": []
  },
  "streaming": "Für sehr große Daten: JSON Lines (JSONL) verwenden"
}
```

## ⚠️ Häufige Fehler und Fallstricke

### 1. Trailing Commas
```json
{
  "falsch": [
    1,
    2,
    3,
  ],
  "richtig": [
    1,
    2,
    3
  ]
}
```

### 2. Einfache Anführungszeichen
```json
{
  "falsch": 'single quotes',
  "richtig": "double quotes"
}
```

### 3. Kommentare
```json
{
  "workaround": "JSON unterstützt keine Kommentare",
  "_comment": "Verwenden Sie stattdessen spezielle Schlüssel",
  "//": "Oder Schlüssel die wie Kommentare aussehen",
  "hinweis": "JSONC (JSON with Comments) ist eine Erweiterung"
}
```

### 4. Undefined vs. Null
```json
{
  "falsch": undefined,
  "richtig": null,
  "oder": "Schlüssel weglassen"
}
```

### 5. Schlüssel ohne Anführungszeichen
```json
{
  "falsch": {schlüssel: "wert"},
  "richtig": {"schlüssel": "wert"}
}
```

### 6. Mehrzeilige Strings
```json
{
  "falsch": "Zeile 1
Zeile 2",
  "richtig": "Zeile 1\nZeile 2",
  "auch_richtig": "Lange Texte können durch Konkatenation in der Anwendung aufgeteilt werden"
}
```

## 🔍 JSON Varianten und Erweiterungen

### JSON5
Erweitert JSON mit Features aus ES5:
- Kommentare (`//` und `/* */`)
- Trailing Commas
- Unquoted Keys
- Single Quotes
- Mehrzeilige Strings
- Hexadezimale Zahlen

```json5
{
  // Kommentar erlaubt
  unquoted: 'single quotes ok',
  trailing: 'comma ok',
}
```

### JSONC (JSON with Comments)
- Verwendet in VS Code Konfiguration
- Erlaubt `//` und `/* */` Kommentare
- Keine Trailing Commas (meist)

### JSON Lines (JSONL)
- Ein JSON-Objekt pro Zeile
- Gut für Streaming und große Datenmengen

```jsonl
{"name": "Alice", "alter": 30}
{"name": "Bob", "alter": 25}
{"name": "Charlie", "alter": 35}
```

### BSON (Binary JSON)
- Binäres Format von MongoDB
- Zusätzliche Typen (Date, Binary, etc.)
- Effizienter als Text-JSON

## 📚 Zusammenfassung der Datentypen

| Typ | Beispiel | Anmerkungen |
|-----|----------|-------------|
| **String** | `"text"` | Doppelte Anführungszeichen, Escape-Sequenzen |
| **Number** | `42`, `3.14`, `1e10` | Integer oder Float, Dezimal |
| **Boolean** | `true`, `false` | Kleinbuchstaben |
| **Null** | `null` | Repräsentiert "nichts" |
| **Array** | `[1, 2, 3]` | Geordnete Liste |
| **Object** | `{"key": "value"}` | Schlüssel-Wert-Paare |

## 🎓 Verwendungsempfehlungen

**JSON eignet sich besonders für:**
- REST APIs und Webservices
- Konfigurationsdateien (einfach)
- Datenaustausch zwischen Systemen
- Browser-Server-Kommunikation
- NoSQL-Datenbanken (MongoDB, CouchDB)
- Logging und Ereignisse

**JSON ist weniger geeignet für:**
- Komplexe Konfigurationen (YAML besser)
- Dokumente mit Metadaten (XML besser)
- Binärdaten (andere Formate verwenden)
- Menschliche Bearbeitung (Kommentare fehlen)
- Sehr große Datenmengen (binäre Formate besser)

## 🔗 Standards und Spezifikationen

- **RFC 8259** - The JavaScript Object Notation (JSON) Data Interchange Format (aktuell)
- **ECMA-404** - The JSON Data Interchange Syntax
- **RFC 7159** - Vorgängerversion
- **RFC 4627** - Erste Spezifikation

---

[← Zurück zu YAML](YAML_Dokumentation.md) | [Weiter zu XML →](XML_Dokumentation.md) | [Zur Übersicht](README.md)
