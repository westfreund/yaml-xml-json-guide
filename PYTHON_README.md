# Python Konverter und Tools - Anleitung

## 📁 Übersicht der Python-Dateien

### 1. `converter_with_libs.py`
**Konverter MIT Standard-Bibliotheken**
- Verwendet: `json`, `pyyaml`, `xml.etree`
- Vollständig funktional und produktionsreif
- Interaktiver Datenbrowser
- Benutzerfreundliches Menü

### 2. `converter_without_libs.py`
**Konverter OHNE externe Bibliotheken**
- Nur Python Standard-Library (kein `pyyaml`)
- Manuelle Parser-Implementierung
- Zu Lehr- und Demonstrationszwecken
- Vereinfachte YAML-Unterstützung

## 🚀 Installation und Setup

### Voraussetzungen
- Python 3.7 oder höher

### Installation der Abhängigkeiten

Für `converter_with_libs.py`:
```bash
pip install pyyaml
```

Für `converter_without_libs.py`:
```bash
# Keine zusätzlichen Abhängigkeiten erforderlich!
```

## 💻 Verwendung

### Konverter mit Bibliotheken

#### Interaktiver Modus
```bash
python converter_with_libs.py
```

Das interaktive Menü bietet folgende Optionen:
1. **Datei konvertieren** - Konvertierung zwischen beliebigen Formaten
2. **Datei im Browser öffnen** - Interaktive Exploration von Datenstrukturen
3. **Beispieldaten konvertieren** - Schnelle Konvertierung der Beispieldateien
4. **Info über Formate** - Übersicht über YAML, JSON und XML
5. **Beenden**

#### Kommandozeilen-Modus
```bash
# Allgemein
python converter_with_libs.py <input_file> <output_file>

# Beispiele
python converter_with_libs.py example_data.yaml example_output.json
python converter_with_libs.py example_data.json example_output.xml
python converter_with_libs.py example_data.xml example_output.yaml
```

### Konverter ohne Bibliotheken

#### Nur Kommandozeilen-Modus
```bash
# Allgemein
python converter_without_libs.py <input_file> <output_file>

# Beispiele
python converter_without_libs.py example_data.json output.yaml
python converter_without_libs.py example_data.yaml output.xml
python converter_without_libs.py example_data.xml output.json
```

**Hinweis:** Der Konverter ohne Bibliotheken hat eingeschränkte YAML-Unterstützung.

## 🔍 Datenbrowser

Der Datenbrowser (nur in `converter_with_libs.py`) ermöglicht die interaktive Exploration von Datenstrukturen.

### Verfügbare Befehle im Browser:

| Befehl | Beschreibung |
|--------|--------------|
| `0-9` | In Element mit Index navigieren |
| `u` | Eine Ebene nach oben |
| `r` | Zurück zur Root-Ebene |
| `s` | Statistiken anzeigen |
| `t` | Typ-Information anzeigen |
| `h` | Hilfe anzeigen |
| `q` | Browser beenden |

### Beispiel-Session:
```
1. Programm starten: python converter_with_libs.py
2. Option [2] wählen: "Datei im Browser öffnen"
3. Dateipfad eingeben: example_data.yaml
4. Mit Zahlen durch die Struktur navigieren
5. 'u' drücken um zurückzugehen
6. 'q' drücken zum Beenden
```

## 📊 Konvertierungs-Matrix

### Unterstützte Konvertierungen

| Von ↓ / Nach → | YAML | JSON | XML |
|----------------|------|------|-----|
| **YAML** | - | ✅ | ✅ |
| **JSON** | ✅ | - | ✅ |
| **XML** | ✅ | ✅ | - |

## 🔧 Features im Detail

### converter_with_libs.py

**Vorteile:**
- ✅ Vollständige YAML-Unterstützung (Anker, Aliase, mehrzeilige Strings)
- ✅ Robustes Parsing
- ✅ Interaktiver Datenbrowser
- ✅ Fehlerbehandlung und hilfreiche Meldungen
- ✅ Produktionsreif

**Nachteile:**
- ❌ Benötigt externe Bibliothek (pyyaml)

### converter_without_libs.py

**Vorteile:**
- ✅ Keine externen Abhängigkeiten
- ✅ Lehrreich - zeigt Parsing-Grundlagen
- ✅ Leichtgewichtig

**Nachteile:**
- ❌ Eingeschränkte YAML-Unterstützung
- ❌ Keine Anker/Aliase
- ❌ Keine mehrzeiligen Strings (|, >)
- ❌ Vereinfachte Implementierung

## 📝 Beispiele

### Beispiel 1: YAML zu JSON konvertieren

```bash
python converter_with_libs.py example_data.yaml output.json
```

### Beispiel 2: JSON zu XML konvertieren

```bash
python converter_with_libs.py example_data.json output.xml
```

### Beispiel 3: Daten im Browser explorieren

```bash
# Starten Sie das Programm
python converter_with_libs.py

# Wählen Sie Option [2]
# Geben Sie den Pfad ein: example_data.yaml

# Navigieren Sie durch die Struktur:
# - Drücken Sie 0-9 um in Elemente zu navigieren
# - Drücken Sie 'u' um zurückzugehen
# - Drücken Sie 's' für Statistiken
# - Drücken Sie 'q' zum Beenden
```

### Beispiel 4: Batch-Konvertierung

```python
# In Python-Code
from converter_with_libs import DataConverter

converter = DataConverter()

# Konvertiere mehrere Dateien
files = [
    ('data1.yaml', 'data1.json'),
    ('data2.yaml', 'data2.json'),
    ('data3.yaml', 'data3.json')
]

for input_file, output_file in files:
    converter.convert(input_file, output_file)
    print(f"✓ {input_file} → {output_file}")
```

## 🔬 Programmier-API

### DataConverter Klasse

```python
from converter_with_libs import DataConverter

converter = DataConverter()

# Laden
yaml_data = converter.load_yaml('file.yaml')
json_data = converter.load_json('file.json')
xml_data = converter.load_xml('file.xml')

# Speichern
converter.save_yaml(data, 'output.yaml', indent=2)
converter.save_json(data, 'output.json', indent=2)
converter.save_xml(data, 'output.xml', indent=2)

# Konvertieren
converter.convert('input.yaml', 'output.json')
```

### DataBrowser Klasse

```python
from converter_with_libs import DataBrowser, DataConverter

# Lade Daten
converter = DataConverter()
data = converter.load_yaml('example_data.yaml')

# Starte Browser
browser = DataBrowser(data, title="Meine Daten")
browser.browse()  # Interaktiv
```

## ⚠️ Bekannte Einschränkungen

### converter_without_libs.py

1. **YAML:**
   - Keine Anker und Aliase (`&ref`, `*ref`)
   - Keine mehrzeiligen String-Operatoren (`|`, `>`)
   - Kein Flow-Style (`[a, b, c]`)
   - Keine Tags (`!!str`, `!!int`)
   - Keine Multiple Documents (`---`)

2. **XML:**
   - Vereinfachte Attribut-Behandlung
   - Gemischter Inhalt (Text + Elemente) kann Probleme verursachen
   - Keine CDATA-Sections
   - Keine Processing Instructions (außer XML-Deklaration)

3. **JSON:**
   - Vollständig unterstützt ✅

### Beide Konverter

1. **XML → YAML/JSON:**
   - Attribute werden als `@attributes` gespeichert
   - Text-Inhalt wird als `#text` gespeichert
   - Kann zu unerwarteten Strukturen führen

2. **YAML/JSON → XML:**
   - Listen benötigen Wrapper-Elemente
   - Keine automatische Entscheidung Attribut vs. Element
   - Array-Indizes werden nicht beibehalten

## 🐛 Fehlerbehandlung

### Häufige Fehler und Lösungen

#### Fehler: "PyYAML ist nicht installiert"
```bash
# Lösung: PyYAML installieren
pip install pyyaml
```

#### Fehler: "Datei nicht gefunden"
```bash
# Lösung: Überprüfen Sie den Dateipfad
ls -la example_data.yaml
pwd  # Zeigt aktuelles Verzeichnis
```

#### Fehler: "Parsing-Fehler" bei YAML
```bash
# Lösung: Verwenden Sie converter_with_libs.py für komplexe YAML-Dateien
python converter_with_libs.py input.yaml output.json
```

#### Fehler: XML-Konvertierung verliert Daten
```bash
# Ursache: XML-Struktur ist nicht 1:1 auf YAML/JSON übertragbar
# Lösung: Manuell anpassen oder XML-spezifische Tools verwenden
```

## 📊 Performance-Vergleich

| Konverter | Kleine Dateien (<10KB) | Mittlere Dateien (<1MB) | Große Dateien (>1MB) |
|-----------|----------------------|------------------------|---------------------|
| **Mit Libs** | ⚡⚡⚡ Sehr schnell | ⚡⚡⚡ Sehr schnell | ⚡⚡ Schnell |
| **Ohne Libs** | ⚡⚡ Schnell | ⚡ Mittel | ❌ Langsam |

**Empfehlung:** Für große Dateien immer `converter_with_libs.py` verwenden.

## 🎓 Lernressourcen

### Wenn Sie mehr lernen möchten:

1. **YAML:**
   - Offizielle Spezifikation: https://yaml.org/spec/
   - PyYAML Dokumentation: https://pyyaml.org/

2. **JSON:**
   - RFC 8259: https://tools.ietf.org/html/rfc8259
   - JSON Schema: https://json-schema.org/

3. **XML:**
   - W3C XML Spec: https://www.w3.org/XML/
   - Python xml.etree: https://docs.python.org/3/library/xml.etree.elementtree.html

## 🤝 Beitrag und Erweiterungen

### Mögliche Erweiterungen:

1. **Validierung:**
   - JSON Schema Validierung
   - XSD Schema Validierung
   - YAML Schema

2. **Zusätzliche Formate:**
   - TOML
   - CSV
   - INI
   - Properties

3. **Erweiterte Features:**
   - Diff zwischen zwei Dateien
   - Merge von Dateien
   - XPath/JSONPath Abfragen
   - Format-Linting

4. **GUI:**
   - Web-Interface mit Flask
   - Desktop-App mit Tkinter
   - VS Code Extension

## 📞 Support und Fragen

Bei Fragen oder Problemen:

1. Überprüfen Sie diese README
2. Schauen Sie in die Dokumentation (README.md)
3. Überprüfen Sie die Beispieldateien

## 📄 Lizenz

Diese Tools und die Dokumentation stehen zur freien Verwendung zur Verfügung.

---

**Viel Erfolg beim Konvertieren! 🚀**
