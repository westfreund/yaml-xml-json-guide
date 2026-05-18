# YAML, JSON und XML - Umfassende Dokumentation und Beispiele

## 📋 Übersicht

Diese Dokumentation bietet einen vollständigen Überblick über die drei gängigsten Datenformate für Konfiguration und Datenaustausch: **YAML**, **JSON** und **XML**.

## 📚 Dokumentationsstruktur

### 1. Einzelne Formatdokumentationen
- **[YAML Dokumentation](YAML_Dokumentation.md)** - Syntax, Datentypen und Formatierungsregeln
- **[JSON Dokumentation](JSON_Dokumentation.md)** - Syntax, Datentypen und Formatierungsregeln
- **[XML Dokumentation](XML_Dokumentation.md)** - Syntax, Datentypen und Formatierungsregeln

### 2. Vergleich und Entscheidungshilfe
- **[Vergleich und Fazit](Vergleich_und_Fazit.md)** - Tabellarischer Vergleich, Unterschiede und Entscheidungshilfe

### 3. Projekt-Information
- **[Projekt-Entstehung](PROJEKT_ENTSTEHUNG.md)** - Ursprünglicher Prompt und Entstehungsgeschichte

## 🐍 Python-Implementierungen

### Mit Bibliotheken
- **[converter_with_libs.py](converter_with_libs.py)** - Konverter unter Verwendung von `json`, `yaml`, `xml.etree`
- Unterstützt bidirektionale Konvertierung zwischen allen drei Formaten
- Interaktiver Datenbrowser für Exploration der Datenstrukturen

### Ohne Bibliotheken (Diskrete Implementierung)
- **[converter_without_libs.py](converter_without_libs.py)** - Vollständig eigenständige Implementierung
- Manuelles Parsing und Serialisierung
- Keine externen Abhängigkeiten außer Python Standard-Library

### Beispieldaten
- **[example_data.yaml](example_data.yaml)** - Komplexes Beispiel in YAML
- **[example_data.json](example_data.json)** - Dasselbe Beispiel in JSON
- **[example_data.xml](example_data.xml)** - Dasselbe Beispiel in XML

## 🚀 Schnellstart

### Voraussetzungen
```bash
# Für die Variante mit Bibliotheken
pip install pyyaml
```

### Verwendung des Konverters (mit Bibliotheken)
```bash
python converter_with_libs.py
```

### Verwendung des Konverters (ohne Bibliotheken)
```bash
python converter_without_libs.py
```

## 📖 Inhaltsübersicht

| Format | Hauptverwendung | Lesbarkeit | Komplexität |
|--------|----------------|------------|-------------|
| YAML | Konfigurationsdateien | Sehr hoch | Mittel |
| JSON | APIs, Datenaustausch | Hoch | Niedrig |
| XML | Dokumentenformate, Enterprise | Mittel | Hoch |

## 🎯 Empfohlene Lesereihenfolge

1. Beginnen Sie mit der Dokumentation des Formats, das Sie am wenigsten kennen
2. Lesen Sie den [Vergleich und Fazit](Vergleich_und_Fazit.md) für eine Gegenüberstellung
3. Experimentieren Sie mit den Python-Beispielen
4. Nutzen Sie die Konverter-Tools zum praktischen Verständnis

## 📝 Lizenz

Diese Dokumentation und die Beispielcodes stehen zur freien Verwendung zur Verfügung.

---

**Erstellt am:** 18. Mai 2026
