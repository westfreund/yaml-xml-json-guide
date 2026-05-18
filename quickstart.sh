#!/bin/bash
# Schnellstart-Skript für YAML/JSON/XML Konverter

echo "=================================================="
echo "  YAML/JSON/XML Konverter - Schnellstart"
echo "=================================================="
echo ""

# Prüfe Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 ist nicht installiert!"
    echo "Bitte installieren Sie Python 3.7 oder höher."
    exit 1
fi

echo "✓ Python gefunden: $(python3 --version)"
echo ""

# Prüfe PyYAML
if python3 -c "import yaml" 2>/dev/null; then
    echo "✓ PyYAML ist installiert"
else
    echo "⚠ PyYAML ist nicht installiert"
    echo ""
    read -p "Möchten Sie PyYAML jetzt installieren? (j/n): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[JjYy]$ ]]; then
        pip3 install pyyaml
        if [ $? -eq 0 ]; then
            echo "✓ PyYAML erfolgreich installiert"
        else
            echo "❌ Installation fehlgeschlagen"
            exit 1
        fi
    else
        echo "Sie können den Konverter ohne Bibliotheken verwenden:"
        echo "  python3 converter_without_libs.py <input> <output>"
        exit 0
    fi
fi

echo ""
echo "=================================================="
echo "Verfügbare Beispiel-Konvertierungen:"
echo "=================================================="
echo ""
echo "  [1] YAML → JSON"
echo "  [2] YAML → XML"
echo "  [3] JSON → YAML"
echo "  [4] JSON → XML"
echo "  [5] XML → YAML"
echo "  [6] XML → JSON"
echo "  [7] Alle Konvertierungen durchführen"
echo "  [8] Interaktiver Modus starten"
echo "  [9] Datenbrowser starten"
echo "  [0] Beenden"
echo ""

read -p "Wählen Sie eine Option (0-9): " choice

case $choice in
    1)
        echo ""
        echo "Konvertiere YAML → JSON..."
        python3 converter_with_libs.py example_data.yaml example_output.json
        echo "✓ Ausgabe: example_output.json"
        ;;
    2)
        echo ""
        echo "Konvertiere YAML → XML..."
        python3 converter_with_libs.py example_data.yaml example_output.xml
        echo "✓ Ausgabe: example_output.xml"
        ;;
    3)
        echo ""
        echo "Konvertiere JSON → YAML..."
        python3 converter_with_libs.py example_data.json example_output.yaml
        echo "✓ Ausgabe: example_output.yaml"
        ;;
    4)
        echo ""
        echo "Konvertiere JSON → XML..."
        python3 converter_with_libs.py example_data.json example_output.xml
        echo "✓ Ausgabe: example_output.xml"
        ;;
    5)
        echo ""
        echo "Konvertiere XML → YAML..."
        python3 converter_with_libs.py example_data.xml example_output.yaml
        echo "✓ Ausgabe: example_output.yaml"
        ;;
    6)
        echo ""
        echo "Konvertiere XML → JSON..."
        python3 converter_with_libs.py example_data.xml example_output.json
        echo "✓ Ausgabe: example_output.json"
        ;;
    7)
        echo ""
        echo "Führe alle Konvertierungen durch..."
        echo ""
        
        echo "→ YAML → JSON"
        python3 converter_with_libs.py example_data.yaml converted_yaml_to_json.json
        
        echo "→ YAML → XML"
        python3 converter_with_libs.py example_data.yaml converted_yaml_to_xml.xml
        
        echo "→ JSON → YAML"
        python3 converter_with_libs.py example_data.json converted_json_to_yaml.yaml
        
        echo "→ JSON → XML"
        python3 converter_with_libs.py example_data.json converted_json_to_xml.xml
        
        echo "→ XML → YAML"
        python3 converter_with_libs.py example_data.xml converted_xml_to_yaml.yaml
        
        echo "→ XML → JSON"
        python3 converter_with_libs.py example_data.xml converted_xml_to_json.json
        
        echo ""
        echo "✓ Alle Konvertierungen abgeschlossen!"
        echo ""
        echo "Erstellt:"
        ls -lh converted_*
        ;;
    8)
        echo ""
        echo "Starte interaktiven Modus..."
        python3 converter_with_libs.py
        ;;
    9)
        echo ""
        echo "Welche Datei möchten Sie im Browser öffnen?"
        echo "  [1] example_data.yaml"
        echo "  [2] example_data.json"
        echo "  [3] example_data.xml"
        echo "  [4] Andere Datei"
        echo ""
        read -p "Wahl: " browser_choice
        
        case $browser_choice in
            1)
                echo ""
                echo "Öffne example_data.yaml im Browser..."
                python3 -c "
from converter_with_libs import DataConverter, DataBrowser
conv = DataConverter()
data = conv.load_yaml('example_data.yaml')
browser = DataBrowser(data, 'YAML Browser: example_data.yaml')
browser.browse()
"
                ;;
            2)
                echo ""
                echo "Öffne example_data.json im Browser..."
                python3 -c "
from converter_with_libs import DataConverter, DataBrowser
conv = DataConverter()
data = conv.load_json('example_data.json')
browser = DataBrowser(data, 'JSON Browser: example_data.json')
browser.browse()
"
                ;;
            3)
                echo ""
                echo "Öffne example_data.xml im Browser..."
                python3 -c "
from converter_with_libs import DataConverter, DataBrowser
conv = DataConverter()
data = conv.load_xml('example_data.xml')
browser = DataBrowser(data, 'XML Browser: example_data.xml')
browser.browse()
"
                ;;
            4)
                read -p "Dateipfad: " filepath
                python3 converter_with_libs.py <<EOF
2
$filepath
q
EOF
                ;;
        esac
        ;;
    0)
        echo ""
        echo "Auf Wiedersehen!"
        ;;
    *)
        echo ""
        echo "Ungültige Auswahl!"
        exit 1
        ;;
esac

echo ""
echo "=================================================="
echo "Weitere Informationen:"
echo "  - README.md - Hauptdokumentation"
echo "  - PYTHON_README.md - Python-Tools Anleitung"
echo "  - YAML_Dokumentation.md - YAML Details"
echo "  - JSON_Dokumentation.md - JSON Details"
echo "  - XML_Dokumentation.md - XML Details"
echo "  - Vergleich_und_Fazit.md - Format-Vergleich"
echo "=================================================="
