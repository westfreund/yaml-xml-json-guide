# YAML, JSON und XML - Vergleich und Entscheidungshilfe

## 📊 Tabellarischer Vergleich

### 1. Grundlegende Eigenschaften

| Eigenschaft | YAML | JSON | XML |
|-------------|------|------|-----|
| **Vollständiger Name** | YAML Ain't Markup Language | JavaScript Object Notation | eXtensible Markup Language |
| **Erstveröffentlichung** | 2001 | 2001 (standardisiert 2013) | 1998 |
| **Hauptzweck** | Konfiguration, Datenseriali­sierung | Datenaustausch, APIs | Dokumentenmarkup, Enterprise |
| **Lesbarkeit** | ⭐⭐⭐⭐⭐ Sehr hoch | ⭐⭐⭐⭐ Hoch | ⭐⭐⭐ Mittel |
| **Komplexität** | ⭐⭐⭐ Mittel | ⭐⭐ Niedrig | ⭐⭐⭐⭐ Hoch |
| **Verarbeitungs­geschwindigkeit** | ⭐⭐ Langsam | ⭐⭐⭐⭐ Schnell | ⭐⭐⭐ Mittel |
| **Dateigröße** | Klein | Mittel | Groß (verbose) |
| **Dateiendung** | `.yaml`, `.yml` | `.json` | `.xml` |
| **MIME-Type** | `application/yaml` | `application/json` | `application/xml`, `text/xml` |
| **Case-Sensitivity** | Ja | Ja | Ja (Tags und Attribute) |

### 2. Syntax-Vergleich

| Merkmal | YAML | JSON | XML |
|---------|------|------|-----|
| **Strukturierung** | Einrückung (Whitespace) | Geschweifte/eckige Klammern | Tags mit öffnen/schließen |
| **Kommentare** | `#` | ❌ Nicht erlaubt | `<!-- -->` |
| **Schlüssel-Syntax** | `schlüssel: wert` | `"schlüssel": "wert"` | `<schlüssel>wert</schlüssel>` |
| **Anführungszeichen** | Optional für Strings | Erforderlich (doppelt) | Nur für Attributwerte |
| **Arrays/Listen** | `- item` oder `[item]` | `[item]` | `<item>...</item>` wiederholt |
| **Objekte/Maps** | Einrückung oder `{key: val}` | `{"key": "val"}` | Verschachtelte Elemente |
| **Trailing Commas** | Nicht relevant | ❌ Nicht erlaubt | Nicht relevant |
| **Leerzeilen** | Erlaubt, ohne Bedeutung | Erlaubt, ohne Bedeutung | Erlaubt, meist ignoriert |
| **Mehrzeilige Werte** | `|` oder `>` | Escape `\n` | Direkt oder CDATA |

### 3. Datentypen im Vergleich

| Datentyp | YAML | JSON | XML |
|----------|------|------|-----|
| **String** | ✅ Unquoted, `'single'`, `"double"` | ✅ Nur `"double"` | ✅ Text-Inhalt |
| **Integer** | ✅ `42`, `0o755`, `0xFF` | ✅ `42` (nur Dezimal) | ⚠️ Als String, Typ via Schema |
| **Float** | ✅ `3.14`, `.inf`, `.nan` | ✅ `3.14` (kein inf/nan) | ⚠️ Als String, Typ via Schema |
| **Boolean** | ✅ `true/false`, `yes/no`, `on/off` | ✅ Nur `true/false` | ⚠️ Als String, konventionsabhängig |
| **Null** | ✅ `null`, `~`, leer | ✅ Nur `null` | ⚠️ Leeres Element oder Konvention |
| **Datum/Zeit** | ✅ Native ISO 8601 | ❌ Als String | ⚠️ Als String, Typ via Schema |
| **Binärdaten** | ✅ `!!binary` | ❌ Base64 als String | ⚠️ Base64 oder hexBinary via Schema |
| **Array/Liste** | ✅ Sequences | ✅ Arrays | ✅ Wiederholte Elemente |
| **Object/Map** | ✅ Mappings | ✅ Objects | ✅ Verschachtelte Elemente |
| **Set (Menge)** | ✅ `!!set` | ❌ Als Array oder Object | ❌ Konvention |
| **Ordered Map** | ✅ `!!omap` | ⚠️ Abhängig von Implementierung | ⚠️ Reihenfolge meist erhalten |
| **Tupel/Paare** | ✅ `!!pairs` | ❌ Als Array | ❌ Konvention |

### 4. Features und Fähigkeiten

| Feature | YAML | JSON | XML |
|---------|------|------|-----|
| **Kommentare** | ✅ `#` | ❌ | ✅ `<!-- -->` |
| **Anker/Referenzen** | ✅ `&anchor` `*alias` | ❌ | ⚠️ XPointer/ID-IDREF |
| **Schema-Validierung** | ⚠️ Via externe Tools | ✅ JSON Schema | ✅ DTD, XSD (nativ) |
| **Namespaces** | ❌ | ❌ | ✅ Native Unterstützung |
| **Attribute** | ❌ Nur Mappings | ❌ Nur Objects | ✅ Element-Attribute |
| **Gemischter Inhalt** | ❌ | ❌ | ✅ Text + Elemente |
| **Mehrzeilige Strings** | ✅ `|` und `>` | ⚠️ Via `\n` | ✅ Direkt oder CDATA |
| **Typ-Tags** | ✅ `!!int`, `!!str`, etc. | ❌ | ⚠️ Via XSD Schema |
| **Mehrere Dokumente** | ✅ `---` Separator | ❌ | ⚠️ Möglich mit Root-Wrapper |
| **Unicode-Unterstützung** | ✅ Vollständig | ✅ Vollständig | ✅ Vollständig |
| **Streaming** | ⚠️ Limitiert | ⚠️ JSON Lines | ✅ SAX, StAX |
| **Abfragesprache** | ❌ | ⚠️ JSONPath, JMESPath | ✅ XPath, XQuery |
| **Transformation** | ❌ | ❌ | ✅ XSLT |

### 5. Parsing und Tools

| Aspekt | YAML | JSON | XML |
|--------|------|------|-----|
| **Native Browser-Unterstützung** | ❌ | ✅ `JSON.parse()` | ✅ DOM Parser |
| **Parsing-Geschwindigkeit** | Langsam | Sehr schnell | Mittel |
| **Parser-Komplexität** | Hoch | Niedrig | Hoch |
| **Standard-Bibliotheken** | Meist extern | Native in vielen Sprachen | Native in vielen Sprachen |
| **Fehlertoleranz** | Niedrig (strikt) | Niedrig (strikt) | Niedrig (strikt) |
| **Formatierungs-Tools** | Verfügbar | Viele verfügbar | Viele verfügbar |
| **Validierungs-Tools** | Extern | JSON Schema | DTD, XSD (integriert) |
| **IDE-Unterstützung** | ✅ Sehr gut | ✅ Exzellent | ✅ Exzellent |

### 6. Verwendungsszenarien

| Szenario | YAML | JSON | XML |
|----------|------|------|-----|
| **REST APIs** | ⚠️ Selten | ✅ Standard | ❌ Veraltet |
| **SOAP/Web Services** | ❌ | ❌ | ✅ Standard |
| **Konfigurationsdateien** | ✅ Ideal | ⚠️ Möglich | ⚠️ Verbose |
| **CI/CD (GitHub, GitLab)** | ✅ Standard | ⚠️ Selten | ❌ |
| **Container (Docker, K8s)** | ✅ Standard | ⚠️ Alternativ | ❌ |
| **Datenbanken (NoSQL)** | ❌ | ✅ MongoDB, CouchDB | ✅ Einige Native XML DBs |
| **Dokumentenformate** | ❌ | ❌ | ✅ Office, DocBook |
| **Frontend-Entwicklung** | ❌ | ✅ Native | ⚠️ SVG nur |
| **Messaging/Queues** | ⚠️ Selten | ✅ Häufig | ⚠️ SOAP |
| **Log-Dateien** | ⚠️ Möglich | ✅ Structured Logs | ⚠️ Verbose |
| **Package Manager** | ✅ npm (package.json) auch | ✅ npm, composer | ✅ Maven (pom.xml) |

### 7. Vor- und Nachteile im Überblick

#### YAML

| ✅ Vorteile | ❌ Nachteile |
|------------|-------------|
| Sehr menschenlesbar und schreibbar | Langsames Parsing |
| Keine Klammern oder Anführungszeichen nötig | Whitespace-sensitiv (Fehleranfällig) |
| Unterstützt Kommentare | Komplexere Spezifikation |
| Anker und Aliase für Wiederverwendung | Weniger Tool-Unterstützung als JSON |
| Mehrzeilige Strings einfach | Keine native Browser-Unterstützung |
| Native Datentypen (Date, etc.) | Sicherheitsrisiken (Code-Injection möglich) |
| Ideal für Konfigurationen | Inkonsistente Parser-Implementierungen |
| Superset von JSON | Versionskonflikte (1.1 vs 1.2) |

#### JSON

| ✅ Vorteile | ❌ Nachteile |
|------------|-------------|
| Sehr schnelles Parsing | Keine Kommentare |
| Native Browser-Unterstützung | Verbose bei großen Strukturen |
| Einfache, klare Syntax | Trailing Commas nicht erlaubt |
| Weit verbreitete Unterstützung | Keine nativen Datum/Zeit-Typen |
| Sprachunabhängig | Keine Referenzen/Anker |
| Kompakte Darstellung möglich | Anführungszeichen für alles |
| Ideal für APIs | Mehrzeilige Strings umständlich |
| Leicht zu validieren (JSON Schema) | Keine Metadaten/Attribute |

#### XML

| ✅ Vorteile | ❌ Nachteile |
|------------|-------------|
| Selbstbeschreibend | Sehr verbose (große Dateien) |
| Namespace-Unterstützung | Langsamer als JSON |
| Attribute und Elemente | Komplexe Syntax |
| Starke Validierung (DTD, XSD) | Schwer menschenlesbar |
| XPath/XQuery für Abfragen | Parsing-Overhead |
| XSLT für Transformationen | Veraltet für Web APIs |
| Gemischter Inhalt möglich | Mehr Boilerplate-Code |
| Etabliert in Enterprise | Modernere Alternativen verfügbar |
| Metadaten-reich | Redundanz (öffnende/schließende Tags) |

## 🔍 Format-Spezifische Features

### Nur in YAML verfügbar

| Feature | Beschreibung | Beispiel |
|---------|--------------|----------|
| **Anker & Aliase** | Wiederverwendung von Daten | `&ref` und `*ref` |
| **Merge Keys** | Zusammenführen von Maps | `<<: *defaults` |
| **Multiple Documents** | Mehrere Dokumente in einer Datei | `---` Separator |
| **Block Scalar Styles** | Literal (`|`) und Folded (`>`) | Mehrzeilige Strings |
| **Block Chomping** | Kontrolle über trailing newlines | `|-`, `|+`, `|` |
| **Flow/Block Styles** | Kompakte oder ausführliche Syntax | `[a, b]` vs `- a` |
| **Explizite Tags** | Typ-Annotation | `!!int`, `!!str`, `!!binary` |
| **Native Sets** | Set-Datentyp | `!!set {a, b, c}` |
| **Ordered Maps** | Reihenfolge garantiert | `!!omap` |
| **Alternative Boolean-Syntax** | Flexiblere Boolean-Werte | `yes/no`, `on/off` |

### Nur in JSON verfügbar

| Feature | Beschreibung | Hinweis |
|---------|--------------|---------|
| **Native Browser-Parsing** | `JSON.parse()` eingebaut | JavaScript Integration |
| **Einfachste Syntax** | Minimalistische Struktur | Leicht zu parsen |
| **Universelle Tool-Unterstützung** | Breite Akzeptanz | Jede Sprache hat Support |
| **jq Tool** | Mächtiges CLI-Tool für Abfragen | Spezifisch für JSON |

**Hinweis:** JSON hat weniger exklusive Features, da es bewusst minimalistisch designed ist.

### Nur in XML verfügbar

| Feature | Beschreibung | Beispiel |
|---------|--------------|----------|
| **Namespaces** | Vermeidung von Namenskonflikten | `xmlns:prefix` |
| **Attribute** | Metadaten direkt an Elementen | `<elem attr="wert">` |
| **Gemischter Inhalt** | Text und Elemente vermischt | `Text <b>fett</b> mehr Text` |
| **Processing Instructions** | Anweisungen an Prozessoren | `<?xml-stylesheet?>` |
| **CDATA Sections** | Rohdaten ohne Parsing | `<![CDATA[...]]>` |
| **DTD** | Document Type Definition | Inline-Schema |
| **Entity References** | Wiederverwendbare Textbausteine | `&entity;` |
| **XPath** | Native Abfragesprache | `/root/element[1]` |
| **XQuery** | Erweiterte Abfragesprache | SQL-ähnlich für XML |
| **XSLT** | Transformationssprache | XML → HTML/etc. |
| **XLink** | Verlinkung zwischen Dokumenten | Erweiterte Hyperlinks |
| **XPointer** | Fragment-Identifikation | Präzise Element-Referenz |
| **XML Schema Types** | Viele eingebaute Datentypen | `xs:date`, `xs:integer`, etc. |

## 🔄 Konvertierungs-Matrix

### Verlustfreie Konvertierung möglich?

| Von → Nach | YAML | JSON | XML |
|------------|------|------|-----|
| **YAML → JSON** | - | ⚠️ Mit Einschränkungen | ⚠️ Mit Einschränkungen |
| **YAML → XML** | ⚠️ Mit Einschränkungen | - | ⚠️ Mit Einschränkungen |
| **JSON → YAML** | ✅ Ja (JSON ist Subset) | - | ⚠️ Mit Einschränkungen |
| **JSON → XML** | ✅ Ja | - | - |
| **XML → YAML** | ⚠️ Verlust von Attributen | ⚠️ Verlust von Metadaten | - |
| **XML → JSON** | ⚠️ Verlust von Attributen | ⚠️ Verlust von Metadaten | - |

### Konvertierungs-Herausforderungen

#### YAML → JSON
**Probleme:**
- Anker/Aliase müssen aufgelöst werden
- Spezielle YAML-Typen (!!set, !!omap) gehen verloren
- Datum/Zeit-Objekte werden zu Strings
- Multiple Documents nicht unterstützt
- Kommentare gehen verloren

#### YAML → XML
**Probleme:**
- Keine natürliche Mapping von Maps zu XML
- Attribut vs. Element-Entscheidung nötig
- Kommentare bleiben erhalten
- Array-Elemente brauchen Wrapper
- Namenskonventionen unterschiedlich

#### JSON → XML
**Probleme:**
- Arrays brauchen Wrapper-Element oder Konvention
- Keine Attribute (alles wird zu Elementen)
- Null-Werte: leeres Element oder weglassen?
- Schlüsselnamen als Tag-Namen (Validierung nötig)

#### XML → JSON
**Probleme:**
- Attribute vs. Elemente: Unterscheidung geht verloren
- Gemischter Inhalt schwer abzubilden
- Namespaces müssen kodiert werden
- Reihenfolge kann relevant sein
- Processing Instructions gehen verloren
- CDATA wird zu normalem String

#### XML → YAML
**Probleme:**
- Ähnlich wie XML → JSON
- Attribute-Mapping unklar
- Namespaces schwer darstellbar
- Aber: Kommentare bleiben erhalten

#### JSON → YAML
**Probleme:**
- Meist verlustfrei ✅
- JSON ist Subset von YAML
- Nur Formatierung ändert sich

## 🎯 Entscheidungshilfe

### Wann YAML verwenden?

**✅ YAML wählen, wenn:**
- Menschliche Lesbarkeit höchste Priorität hat
- Konfigurationsdateien erstellt werden
- Kommentare wichtig sind
- Entwickler die Dateien manuell bearbeiten
- Wiederverwendung von Konfigurationsteilen nötig (Anker)
- CI/CD-Pipelines konfiguriert werden (GitHub Actions, GitLab CI)
- Container-Orchestrierung (Kubernetes, Docker Compose)
- Ansible Playbooks
- Mehrzeilige Texte häufig vorkommen

**❌ YAML vermeiden, wenn:**
- Performance kritisch ist
- APIs implementiert werden
- Browser-Kompatibilität benötigt wird
- Einfachheit vor Funktionalität geht
- Automatische Generierung ohne menschliche Bearbeitung
- Strikte Validierung erforderlich ist
- Das Team mit Whitespace-basierten Formaten kämpft

**💼 Typische Anwendungsfälle:**
- `.github/workflows/*.yml` - GitHub Actions
- `docker-compose.yml` - Docker Services
- `.gitlab-ci.yml` - GitLab CI/CD
- Kubernetes Manifests
- Ansible Playbooks
- OpenAPI/Swagger Specs
- Konfigurationsdateien für Tools

---

### Wann JSON verwenden?

**✅ JSON wählen, wenn:**
- REST APIs gebaut werden
- Browser-Kompatibilität erforderlich ist
- Performance wichtig ist (schnelles Parsing)
- Daten zwischen Systemen ausgetauscht werden
- NoSQL-Datenbanken verwendet werden
- Einfachheit und Standardisierung wichtig sind
- JavaScript/TypeScript-Projekte
- Keine Kommentare benötigt werden
- Logging und strukturierte Daten

**❌ JSON vermeiden, wenn:**
- Kommentare erforderlich sind
- Menschliche Lesbarkeit wichtiger als Parsing-Speed
- Komplexe Konfigurationen mit Wiederholungen
- Sehr große Textblöcke
- Metadaten zusätzlich zu Daten nötig

**💼 Typische Anwendungsfälle:**
- `package.json` - npm/Node.js Dependencies
- `tsconfig.json` - TypeScript-Konfiguration
- REST API Requests/Responses
- MongoDB-Dokumente
- Konfiguration für VS Code
- `.eslintrc.json` - ESLint Config
- Web-APIs generell
- Structured Logging

---

### Wann XML verwenden?

**✅ XML wählen, wenn:**
- Enterprise-Integration erforderlich ist
- SOAP Web Services verwendet werden
- Starke Validierung mit Schemas nötig (DTD, XSD)
- Namespaces zur Vermeidung von Konflikten
- Gemischter Inhalt (Text + Markup) benötigt wird
- Dokument-orientierte Daten (mit Metadaten)
- Transformation von Daten nötig (XSLT)
- Abfragen über komplexe Strukturen (XPath/XQuery)
- Bestehendes XML-basiertes System
- Office-Dokumente (.docx, .xlsx)

**❌ XML vermeiden, wenn:**
- REST APIs gebaut werden (JSON bevorzugen)
- Einfache Konfigurationen (YAML besser)
- Performance kritisch ist
- Menschliche Lesbarkeit wichtig ist
- Dateigrößen minimiert werden sollen
- Moderne Web-Entwicklung

**💼 Typische Anwendungsfälle:**
- `pom.xml` - Maven Build-Konfiguration
- Android Layouts (`activity_main.xml`)
- SVG-Grafiken
- RSS/Atom Feeds
- SOAP Web Services
- Office Open XML (`.docx`, `.xlsx`)
- XHTML
- Konfiguration von Java Enterprise Apps

---

## 📋 Entscheidungsbaum

```
Brauchen Sie...

│
├─ Eine REST API?
│  └─ → JSON ✅
│
├─ Eine Konfigurationsdatei?
│  ├─ Mit Kommentaren und sehr lesbar?
│  │  └─ → YAML ✅
│  └─ Einfach und ohne Kommentare?
│     └─ → JSON ✅
│
├─ SOAP Web Services?
│  └─ → XML ✅
│
├─ Dokumente mit Markup?
│  └─ → XML ✅
│
├─ NoSQL-Datenbank (MongoDB)?
│  └─ → JSON ✅
│
├─ Container-Orchestrierung (Kubernetes)?
│  └─ → YAML ✅
│
├─ CI/CD-Pipeline?
│  └─ → YAML ✅
│
├─ Enterprise-Integration?
│  └─ → XML ✅
│
├─ Maximale Performance?
│  └─ → JSON ✅
│
├─ Schema-Validierung?
│  ├─ Native und strikt?
│  │  └─ → XML (XSD) ✅
│  └─ JSON Schema ausreichend?
│     └─ → JSON ✅
│
└─ Maximale Lesbarkeit für Menschen?
   └─ → YAML ✅
```

## 🏆 Zusammenfassung und Empfehlungen

### Generelle Richtlinien

1. **Für neue REST APIs**: JSON verwenden (Industriestandard)
2. **Für Konfigurationsdateien**: YAML verwenden (lesbar, wartbar)
3. **Für Enterprise/Legacy**: XML nur wenn erforderlich
4. **Für Frontend**: JSON (native Browser-Unterstützung)
5. **Für DevOps**: YAML (Docker, Kubernetes, CI/CD)

### Performance-Vergleich

| Format | Parsing-Speed | Datei-Größe | Memory-Usage |
|--------|--------------|-------------|--------------|
| JSON | ⚡⚡⚡⚡⚡ Sehr schnell | 📦📦📦 Mittel | 💾💾💾 Mittel |
| YAML | ⚡⚡ Langsam | 📦📦 Klein | 💾💾💾 Mittel |
| XML | ⚡⚡⚡ Mittel | 📦📦📦📦 Groß | 💾💾💾💾 Hoch |

### Lernkurve

| Format | Einsteiger | Fortgeschritten | Experte |
|--------|-----------|----------------|---------|
| JSON | ✅ Einfach | ✅ Einfach | ✅ Einfach |
| YAML | ✅ Einfach | ⚠️ Fallstricke | ⚠️ Komplex |
| XML | ⚠️ Mittel | ⚠️ Komplex | ⚠️ Sehr komplex |

### Ökosystem-Unterstützung (2026)

| Format | Tools | Libraries | Community |
|--------|-------|-----------|-----------|
| JSON | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| YAML | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| XML | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ (abnehmend) |

## 🎓 Fazit

### Das richtige Format wählen

Es gibt kein "bestes" Format - nur das beste Format für Ihren spezifischen Anwendungsfall:

- **JSON** ist der sichere Standard für die meisten modernen Anwendungen, insbesondere Web-APIs und Datenaustausch.

- **YAML** ist ideal für Konfigurationen und Szenarien, wo Menschen die Dateien lesen und bearbeiten, insbesondere im DevOps-Bereich.

- **XML** ist nach wie vor wichtig in Enterprise-Umgebungen und für dokumenten-orientierte Anwendungen, verliert aber an Popularität für neue Projekte.

### Trends und Zukunft

**JSON**: Weiterhin dominant im Web- und API-Bereich. Wird auch in Zukunft der Standard bleiben.

**YAML**: Wächst im DevOps-Bereich (Kubernetes, CI/CD). Wird für Konfigurationen weiter an Bedeutung gewinnen.

**XML**: Rückläufig für neue Projekte, aber etabliert in Legacy-Systemen und spezifischen Domains (Office, Enterprise). Wird nicht verschwinden, aber weniger für neue Projekte gewählt.

### Pragmatischer Rat

1. **Standardmäßig JSON verwenden**, außer es gibt einen guten Grund dagegen
2. **YAML für Konfigurationen**, wenn Kommentare und Lesbarkeit wichtig sind
3. **XML nur wenn erforderlich** (Legacy-Systeme, spezifische Standards)
4. **Werkzeuge nutzen** um zwischen Formaten zu konvertieren wenn nötig
5. **Team-Präferenzen respektieren** und Konsistenz wahren

---

[← Zurück zu XML](XML_Dokumentation.md) | [Zur Übersicht](README.md)
