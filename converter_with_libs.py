#!/usr/bin/env python3
"""
Daten-Konverter und Browser mit Standard-Bibliotheken
======================================================

Dieses Tool konvertiert zwischen YAML, JSON und XML unter Verwendung
von Standard-Python-Bibliotheken (json, yaml, xml.etree).

Features:
- Bidirektionale Konvertierung zwischen allen drei Formaten
- Interaktiver Datenbrowser zur Exploration von Strukturen
- Validierung und Pretty-Printing
- Batch-Konvertierung mehrerer Dateien
- Fehlerbehandlung und hilfreiche Meldungen

Abhängigkeiten:
    pip install pyyaml

Autor: Generiert für Dokumentationszwecke
Datum: 18. Mai 2026
"""

import json
import xml.etree.ElementTree as ET
from xml.dom import minidom
from pathlib import Path
from typing import Any, Dict, List, Union
import sys

# PyYAML ist nicht in der Standard-Library, wird aber häufig verwendet
try:
    import yaml
except ImportError:
    print("FEHLER: PyYAML ist nicht installiert.")
    print("Bitte installieren Sie es mit: pip install pyyaml")
    sys.exit(1)


class DataConverter:
    """Haupt-Konverter-Klasse für YAML, JSON und XML."""
    
    def __init__(self):
        self.supported_formats = ['yaml', 'yml', 'json', 'xml']
    
    # ========== YAML FUNKTIONEN ==========
    
    def load_yaml(self, filepath: str) -> Any:
        """
        Lädt YAML-Datei und gibt Python-Objekt zurück.
        
        Args:
            filepath: Pfad zur YAML-Datei
            
        Returns:
            Python-Objekt (dict, list, etc.)
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise ValueError(f"YAML-Parsing-Fehler: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Datei nicht gefunden: {filepath}")
    
    def save_yaml(self, data: Any, filepath: str, indent: int = 2) -> None:
        """
        Speichert Python-Objekt als YAML-Datei.
        
        Args:
            data: Python-Objekt zum Speichern
            filepath: Ziel-Dateipfad
            indent: Einrückungstiefe (Standard: 2)
        """
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                yaml.dump(
                    data,
                    f,
                    default_flow_style=False,
                    allow_unicode=True,
                    sort_keys=False,
                    indent=indent
                )
        except Exception as e:
            raise ValueError(f"YAML-Schreibfehler: {e}")
    
    # ========== JSON FUNKTIONEN ==========
    
    def load_json(self, filepath: str) -> Any:
        """
        Lädt JSON-Datei und gibt Python-Objekt zurück.
        
        Args:
            filepath: Pfad zur JSON-Datei
            
        Returns:
            Python-Objekt (dict, list, etc.)
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"JSON-Parsing-Fehler: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Datei nicht gefunden: {filepath}")
    
    def save_json(self, data: Any, filepath: str, indent: int = 2) -> None:
        """
        Speichert Python-Objekt als JSON-Datei.
        
        Args:
            data: Python-Objekt zum Speichern
            filepath: Ziel-Dateipfad
            indent: Einrückungstiefe (Standard: 2)
        """
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(
                    data,
                    f,
                    ensure_ascii=False,
                    indent=indent,
                    sort_keys=False
                )
        except Exception as e:
            raise ValueError(f"JSON-Schreibfehler: {e}")
    
    # ========== XML FUNKTIONEN ==========
    
    def load_xml(self, filepath: str) -> Dict[str, Any]:
        """
        Lädt XML-Datei und konvertiert zu Python-Dictionary.
        
        Args:
            filepath: Pfad zur XML-Datei
            
        Returns:
            Python-Dictionary
        """
        try:
            tree = ET.parse(filepath)
            root = tree.getroot()
            return {root.tag: self._element_to_dict(root)}
        except ET.ParseError as e:
            raise ValueError(f"XML-Parsing-Fehler: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Datei nicht gefunden: {filepath}")
    
    def save_xml(self, data: Dict[str, Any], filepath: str, indent: int = 2) -> None:
        """
        Speichert Python-Dictionary als XML-Datei.
        
        Args:
            data: Python-Dictionary zum Speichern
            filepath: Ziel-Dateipfad
            indent: Einrückungstiefe (Standard: 2)
        """
        try:
            # Erstelle Root-Element
            if len(data) == 1:
                root_key = list(data.keys())[0]
                root = self._dict_to_element(root_key, data[root_key])
            else:
                root = self._dict_to_element('root', data)
            
            # Pretty Print
            rough_string = ET.tostring(root, encoding='utf-8')
            reparsed = minidom.parseString(rough_string)
            pretty_xml = reparsed.toprettyxml(indent=' ' * indent, encoding='utf-8')
            
            # Schreibe in Datei
            with open(filepath, 'wb') as f:
                f.write(pretty_xml)
                
        except Exception as e:
            raise ValueError(f"XML-Schreibfehler: {e}")
    
    def _element_to_dict(self, element: ET.Element) -> Any:
        """
        Konvertiert XML-Element rekursiv zu Python-Dictionary.
        
        Args:
            element: XML Element
            
        Returns:
            Python-Objekt (dict, list, str, etc.)
        """
        # Sammle Attribute
        result = {}
        if element.attrib:
            result['@attributes'] = element.attrib
        
        # Verarbeite Kind-Elemente
        children = list(element)
        
        if not children:
            # Keine Kinder: Gib Text zurück
            text = element.text
            if not text or text.strip() == '':
                return result if result else None
            if result:
                result['#text'] = text.strip()
                return result
            return text.strip()
        
        # Gruppiere Kinder nach Tag-Namen
        child_dict: Dict[str, List] = {}
        for child in children:
            child_data = self._element_to_dict(child)
            if child.tag not in child_dict:
                child_dict[child.tag] = []
            child_dict[child.tag].append(child_data)
        
        # Konvertiere Listen mit einem Element zu einzelnem Wert
        for key, value in child_dict.items():
            if len(value) == 1:
                result[key] = value[0]
            else:
                result[key] = value
        
        # Füge Text hinzu wenn vorhanden
        if element.text and element.text.strip():
            result['#text'] = element.text.strip()
        
        return result
    
    def _dict_to_element(self, tag: str, data: Any) -> ET.Element:
        """
        Konvertiert Python-Objekt rekursiv zu XML-Element.
        
        Args:
            tag: Tag-Name für Element
            data: Python-Objekt
            
        Returns:
            XML Element
        """
        element = ET.Element(tag)
        
        if data is None:
            return element
        
        if isinstance(data, (str, int, float, bool)):
            element.text = str(data)
            return element
        
        if isinstance(data, list):
            # Listen erfordern Wrapper (hier nicht optimal)
            # Für bessere XML-Struktur sollten Listen anders behandelt werden
            for i, item in enumerate(data):
                child = self._dict_to_element('item', item)
                element.append(child)
            return element
        
        if isinstance(data, dict):
            # Behandle Attribute
            if '@attributes' in data:
                for attr_key, attr_val in data['@attributes'].items():
                    element.set(attr_key, str(attr_val))
            
            # Behandle Text
            if '#text' in data:
                element.text = str(data['#text'])
            
            # Behandle Kind-Elemente
            for key, value in data.items():
                if key in ('@attributes', '#text'):
                    continue
                
                if isinstance(value, list):
                    for item in value:
                        child = self._dict_to_element(key, item)
                        element.append(child)
                else:
                    child = self._dict_to_element(key, value)
                    element.append(child)
        
        return element
    
    # ========== KONVERTIERUNGS-FUNKTIONEN ==========
    
    def convert(self, input_file: str, output_file: str, 
                input_format: str = None, output_format: str = None) -> None:
        """
        Konvertiert zwischen Formaten.
        
        Args:
            input_file: Eingabedatei-Pfad
            output_file: Ausgabedatei-Pfad
            input_format: Eingabeformat (optional, wird aus Dateiendung erkannt)
            output_format: Ausgabeformat (optional, wird aus Dateiendung erkannt)
        """
        # Erkenne Formate aus Dateiendungen wenn nicht angegeben
        if not input_format:
            input_format = Path(input_file).suffix.lstrip('.')
        if not output_format:
            output_format = Path(output_file).suffix.lstrip('.')
        
        # Validiere Formate
        if input_format not in self.supported_formats:
            raise ValueError(f"Nicht unterstütztes Eingabeformat: {input_format}")
        if output_format not in self.supported_formats:
            raise ValueError(f"Nicht unterstütztes Ausgabeformat: {output_format}")
        
        # Lade Daten
        print(f"Lade {input_format.upper()}-Datei: {input_file}")
        
        if input_format in ('yaml', 'yml'):
            data = self.load_yaml(input_file)
        elif input_format == 'json':
            data = self.load_json(input_file)
        elif input_format == 'xml':
            data = self.load_xml(input_file)
        else:
            raise ValueError(f"Format nicht implementiert: {input_format}")
        
        # Speichere Daten
        print(f"Speichere als {output_format.upper()}: {output_file}")
        
        if output_format in ('yaml', 'yml'):
            self.save_yaml(data, output_file)
        elif output_format == 'json':
            self.save_json(data, output_file)
        elif output_format == 'xml':
            self.save_xml(data, output_file)
        else:
            raise ValueError(f"Format nicht implementiert: {output_format}")
        
        print("✓ Konvertierung erfolgreich!")


class DataBrowser:
    """Interaktiver Browser für Datenstrukturen."""
    
    def __init__(self, data: Any, title: str = "Daten-Browser"):
        self.data = data
        self.title = title
        self.current_path = []
        self.current_data = data
    
    def browse(self) -> None:
        """Startet den interaktiven Browser."""
        while True:
            self._display_current()
            
            choice = input("\nWahl (oder 'h' für Hilfe): ").strip().lower()
            
            if choice == 'q':
                print("Browser beendet.")
                break
            elif choice == 'h':
                self._show_help()
            elif choice == 'u':
                self._navigate_up()
            elif choice == 'r':
                self._navigate_root()
            elif choice == 's':
                self._show_statistics()
            elif choice == 't':
                self._show_type()
            elif choice.isdigit():
                self._navigate_into(int(choice))
            else:
                print("Ungültige Eingabe. Drücken Sie 'h' für Hilfe.")
    
    def _display_current(self) -> None:
        """Zeigt aktuelle Position und Daten an."""
        print("\n" + "=" * 70)
        print(f"{self.title}")
        print("=" * 70)
        
        # Zeige Pfad
        if self.current_path:
            path_str = " → ".join(str(p) for p in self.current_path)
            print(f"Pfad: Root → {path_str}")
        else:
            print("Pfad: Root")
        
        print("-" * 70)
        
        # Zeige Daten
        self._display_data(self.current_data)
    
    def _display_data(self, data: Any, max_items: int = 20) -> None:
        """Zeigt Daten in übersichtlicher Form."""
        if isinstance(data, dict):
            print(f"Dictionary mit {len(data)} Einträgen:")
            print()
            for i, (key, value) in enumerate(data.items()):
                if i >= max_items:
                    print(f"... und {len(data) - max_items} weitere Einträge")
                    break
                
                value_preview = self._get_preview(value)
                print(f"  [{i}] {key}: {value_preview}")
        
        elif isinstance(data, list):
            print(f"Liste mit {len(data)} Elementen:")
            print()
            for i, item in enumerate(data):
                if i >= max_items:
                    print(f"... und {len(data) - max_items} weitere Elemente")
                    break
                
                item_preview = self._get_preview(item)
                print(f"  [{i}] {item_preview}")
        
        else:
            print("Wert:")
            print()
            if isinstance(data, str) and len(data) > 200:
                print(f"  {data[:200]}...")
                print(f"  (Gesamt: {len(data)} Zeichen)")
            else:
                print(f"  {data}")
    
    def _get_preview(self, value: Any, max_length: int = 60) -> str:
        """Erstellt Vorschau-String für einen Wert."""
        if isinstance(value, dict):
            return f"<Dictionary mit {len(value)} Einträgen>"
        elif isinstance(value, list):
            return f"<Liste mit {len(value)} Elementen>"
        elif isinstance(value, str):
            if len(value) > max_length:
                return f'"{value[:max_length]}..."'
            return f'"{value}"'
        elif value is None:
            return "<None>"
        else:
            return str(value)
    
    def _navigate_into(self, index: int) -> None:
        """Navigiert in ein Element hinein."""
        if isinstance(self.current_data, dict):
            keys = list(self.current_data.keys())
            if 0 <= index < len(keys):
                key = keys[index]
                self.current_path.append(key)
                self.current_data = self.current_data[key]
            else:
                print(f"Index {index} außerhalb des Bereichs (0-{len(keys)-1})")
        
        elif isinstance(self.current_data, list):
            if 0 <= index < len(self.current_data):
                self.current_path.append(f"[{index}]")
                self.current_data = self.current_data[index]
            else:
                print(f"Index {index} außerhalb des Bereichs (0-{len(self.current_data)-1})")
        
        else:
            print("Kann nicht tiefer navigieren (primitiver Wert)")
    
    def _navigate_up(self) -> None:
        """Navigiert eine Ebene nach oben."""
        if not self.current_path:
            print("Bereits auf Root-Ebene")
            return
        
        # Baue Daten neu auf von Root
        self.current_path.pop()
        self.current_data = self.data
        
        for path_element in self.current_path:
            if isinstance(path_element, str) and path_element.startswith('['):
                # Array-Index
                index = int(path_element.strip('[]'))
                self.current_data = self.current_data[index]
            else:
                # Dictionary-Key
                self.current_data = self.current_data[path_element]
    
    def _navigate_root(self) -> None:
        """Navigiert zurück zur Root-Ebene."""
        self.current_path = []
        self.current_data = self.data
        print("Zurück zur Root-Ebene")
    
    def _show_statistics(self) -> None:
        """Zeigt Statistiken über die aktuellen Daten."""
        stats = self._calculate_stats(self.current_data)
        
        print("\n" + "=" * 40)
        print("Statistiken:")
        print("=" * 40)
        for key, value in stats.items():
            print(f"  {key}: {value}")
        
        input("\nDrücken Sie Enter um fortzufahren...")
    
    def _calculate_stats(self, data: Any) -> Dict[str, Any]:
        """Berechnet Statistiken für Daten."""
        stats = {
            'Typ': type(data).__name__
        }
        
        if isinstance(data, dict):
            stats['Anzahl Schlüssel'] = len(data)
            stats['Schlüssel'] = ', '.join(list(data.keys())[:5])
            if len(data) > 5:
                stats['Schlüssel'] += ', ...'
        
        elif isinstance(data, list):
            stats['Anzahl Elemente'] = len(data)
            if data:
                types = set(type(item).__name__ for item in data)
                stats['Element-Typen'] = ', '.join(types)
        
        elif isinstance(data, str):
            stats['Länge'] = len(data)
            stats['Zeilen'] = data.count('\n') + 1
        
        elif isinstance(data, (int, float)):
            stats['Wert'] = data
        
        return stats
    
    def _show_type(self) -> None:
        """Zeigt detaillierte Typ-Information."""
        print(f"\nTyp: {type(self.current_data)}")
        print(f"Repr: {repr(self.current_data)[:200]}")
        
        input("\nDrücken Sie Enter um fortzufahren...")
    
    def _show_help(self) -> None:
        """Zeigt Hilfe-Menü."""
        print("\n" + "=" * 40)
        print("Hilfe - Verfügbare Befehle:")
        print("=" * 40)
        print("  0-9     - In Element mit Index navigieren")
        print("  u       - Eine Ebene nach oben")
        print("  r       - Zurück zur Root-Ebene")
        print("  s       - Statistiken anzeigen")
        print("  t       - Typ-Information anzeigen")
        print("  h       - Diese Hilfe anzeigen")
        print("  q       - Browser beenden")
        print("=" * 40)
        
        input("\nDrücken Sie Enter um fortzufahren...")


def interactive_menu():
    """Hauptmenü für interaktive Nutzung."""
    converter = DataConverter()
    
    print("=" * 70)
    print("  YAML / JSON / XML Konverter und Browser")
    print("  Mit Standard-Bibliotheken")
    print("=" * 70)
    
    while True:
        print("\n" + "=" * 70)
        print("Hauptmenü:")
        print("=" * 70)
        print("  [1] Datei konvertieren")
        print("  [2] Datei im Browser öffnen")
        print("  [3] Beispieldaten konvertieren")
        print("  [4] Info über Formate")
        print("  [5] Beenden")
        print("=" * 70)
        
        choice = input("\nWählen Sie eine Option (1-5): ").strip()
        
        if choice == '1':
            convert_file_interactive(converter)
        elif choice == '2':
            browse_file_interactive(converter)
        elif choice == '3':
            convert_example_files(converter)
        elif choice == '4':
            show_format_info()
        elif choice == '5':
            print("\nAuf Wiedersehen!")
            break
        else:
            print("\nUngültige Wahl, bitte versuchen Sie es erneut.")


def convert_file_interactive(converter: DataConverter):
    """Interaktive Dateikonvertierung."""
    print("\n" + "-" * 70)
    print("Datei konvertieren")
    print("-" * 70)
    
    input_file = input("Eingabedatei-Pfad: ").strip()
    if not input_file:
        print("Abgebrochen.")
        return
    
    output_file = input("Ausgabedatei-Pfad: ").strip()
    if not output_file:
        print("Abgebrochen.")
        return
    
    try:
        converter.convert(input_file, output_file)
    except Exception as e:
        print(f"\n✗ FEHLER: {e}")


def browse_file_interactive(converter: DataConverter):
    """Interaktives Durchsuchen einer Datei."""
    print("\n" + "-" * 70)
    print("Datei im Browser öffnen")
    print("-" * 70)
    
    filepath = input("Dateipfad: ").strip()
    if not filepath:
        print("Abgebrochen.")
        return
    
    try:
        # Erkenne Format
        ext = Path(filepath).suffix.lstrip('.')
        
        if ext in ('yaml', 'yml'):
            data = converter.load_yaml(filepath)
        elif ext == 'json':
            data = converter.load_json(filepath)
        elif ext == 'xml':
            data = converter.load_xml(filepath)
        else:
            print(f"Nicht unterstütztes Format: {ext}")
            return
        
        # Starte Browser
        browser = DataBrowser(data, f"Browser: {Path(filepath).name}")
        browser.browse()
        
    except Exception as e:
        print(f"\n✗ FEHLER: {e}")


def convert_example_files(converter: DataConverter):
    """Konvertiert Beispieldaten zwischen Formaten."""
    print("\n" + "-" * 70)
    print("Beispieldaten konvertieren")
    print("-" * 70)
    print("\nVerfügbare Konvertierungen:")
    print("  [1] example_data.yaml → example_data_converted.json")
    print("  [2] example_data.yaml → example_data_converted.xml")
    print("  [3] example_data.json → example_data_converted.yaml")
    print("  [4] example_data.json → example_data_converted.xml")
    print("  [5] example_data.xml → example_data_converted.yaml")
    print("  [6] example_data.xml → example_data_converted.json")
    print("  [7] Alle Konvertierungen durchführen")
    
    choice = input("\nWählen Sie eine Option (1-7): ").strip()
    
    conversions = {
        '1': ('example_data.yaml', 'example_data_converted.json'),
        '2': ('example_data.yaml', 'example_data_converted.xml'),
        '3': ('example_data.json', 'example_data_converted.yaml'),
        '4': ('example_data.json', 'example_data_converted.xml'),
        '5': ('example_data.xml', 'example_data_converted.yaml'),
        '6': ('example_data.xml', 'example_data_converted.json'),
    }
    
    try:
        if choice == '7':
            print("\nFühre alle Konvertierungen durch...\n")
            for input_file, output_file in conversions.values():
                print(f"\n{input_file} → {output_file}")
                converter.convert(input_file, output_file)
        elif choice in conversions:
            input_file, output_file = conversions[choice]
            converter.convert(input_file, output_file)
        else:
            print("Ungültige Wahl.")
            return
        
        print("\n✓ Konvertierung(en) abgeschlossen!")
        
    except Exception as e:
        print(f"\n✗ FEHLER: {e}")


def show_format_info():
    """Zeigt Informationen über die unterstützten Formate."""
    print("\n" + "=" * 70)
    print("Format-Informationen")
    print("=" * 70)
    
    print("\nYAML (YAML Ain't Markup Language)")
    print("-" * 70)
    print("  • Sehr menschenlesbar")
    print("  • Whitespace-basierte Strukturierung")
    print("  • Unterstützt Kommentare (#)")
    print("  • Gut für Konfigurationsdateien")
    print("  • Dateierweiterung: .yaml, .yml")
    
    print("\nJSON (JavaScript Object Notation)")
    print("-" * 70)
    print("  • Weit verbreitet für APIs")
    print("  • Schnelles Parsing")
    print("  • Strikte Syntax")
    print("  • Keine Kommentare")
    print("  • Dateierweiterung: .json")
    
    print("\nXML (eXtensible Markup Language)")
    print("-" * 70)
    print("  • Selbstbeschreibend mit Tags")
    print("  • Unterstützt Attribute")
    print("  • Unterstützt Kommentare (<!-- -->)")
    print("  • Gut für Dokumente und Enterprise")
    print("  • Dateierweiterung: .xml")
    
    print("\n" + "=" * 70)
    
    input("\nDrücken Sie Enter um fortzufahren...")


def main():
    """Hauptfunktion."""
    if len(sys.argv) > 1:
        # Kommandozeilen-Modus
        if len(sys.argv) < 3:
            print("Verwendung: python converter_with_libs.py <input_file> <output_file>")
            sys.exit(1)
        
        converter = DataConverter()
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        
        try:
            converter.convert(input_file, output_file)
        except Exception as e:
            print(f"FEHLER: {e}")
            sys.exit(1)
    else:
        # Interaktiver Modus
        try:
            interactive_menu()
        except KeyboardInterrupt:
            print("\n\nProgramm durch Benutzer abgebrochen.")
            sys.exit(0)


if __name__ == '__main__':
    main()
