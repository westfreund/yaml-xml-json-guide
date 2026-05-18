#!/usr/bin/env python3
"""
Daten-Konverter OHNE externe Bibliotheken
==========================================

Vollständig eigenständige Implementierung von Parsern und Serialisierern
für YAML, JSON und XML - OHNE Verwendung externer Bibliotheken.

Verwendet nur Python Standard-Library (keine pyyaml, lxml, etc.)

HINWEIS: Diese Implementierung ist zu Lehr- und Demonstrationszwecken.
Für Produktionsumgebungen sollten etablierte Bibliotheken verwendet werden!

Features:
- Manuelles Parsing von JSON, YAML (vereinfacht) und XML
- Manuelle Serialisierung in alle drei Formate
- Konvertierung zwischen Formaten
- Einfacher Datenbrowser

Einschränkungen:
- YAML-Support ist vereinfacht (Basic-Features)
- Keine vollständige YAML-Spezifikation
- XML-Attribute werden vereinfacht behandelt
- Keine Schema-Validierung

Autor: Generiert für Dokumentationszwecke
Datum: 18. Mai 2026
"""

import re
import sys
from typing import Any, Dict, List, Union, Tuple
from html import escape as html_escape, unescape as html_unescape


# ============================================================================
# JSON PARSER UND SERIALIZER (Ohne json-Modul)
# ============================================================================

class SimpleJSONParser:
    """Einfacher JSON-Parser ohne Verwendung des json-Moduls."""
    
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.length = len(text)
    
    def parse(self) -> Any:
        """Hauptmethode zum Parsen von JSON."""
        self._skip_whitespace()
        result = self._parse_value()
        self._skip_whitespace()
        
        if self.pos < self.length:
            raise ValueError(f"Unerwartete Zeichen nach JSON-Ende an Position {self.pos}")
        
        return result
    
    def _skip_whitespace(self):
        """Überspringt Whitespace-Zeichen."""
        while self.pos < self.length and self.text[self.pos] in ' \t\n\r':
            self.pos += 1
    
    def _parse_value(self) -> Any:
        """Parst einen JSON-Wert."""
        self._skip_whitespace()
        
        if self.pos >= self.length:
            raise ValueError("Unerwartetes Ende beim Parsen eines Wertes")
        
        char = self.text[self.pos]
        
        if char == '"':
            return self._parse_string()
        elif char == '{':
            return self._parse_object()
        elif char == '[':
            return self._parse_array()
        elif char == 't':
            return self._parse_true()
        elif char == 'f':
            return self._parse_false()
        elif char == 'n':
            return self._parse_null()
        elif char == '-' or char.isdigit():
            return self._parse_number()
        else:
            raise ValueError(f"Unerwartetes Zeichen '{char}' an Position {self.pos}")
    
    def _parse_string(self) -> str:
        """Parst einen JSON-String."""
        if self.text[self.pos] != '"':
            raise ValueError("String muss mit \" beginnen")
        
        self.pos += 1
        start = self.pos
        result = []
        
        while self.pos < self.length:
            char = self.text[self.pos]
            
            if char == '"':
                self.pos += 1
                return ''.join(result)
            elif char == '\\':
                self.pos += 1
                if self.pos >= self.length:
                    raise ValueError("Unvollständige Escape-Sequenz")
                
                escape_char = self.text[self.pos]
                if escape_char == '"':
                    result.append('"')
                elif escape_char == '\\':
                    result.append('\\')
                elif escape_char == '/':
                    result.append('/')
                elif escape_char == 'b':
                    result.append('\b')
                elif escape_char == 'f':
                    result.append('\f')
                elif escape_char == 'n':
                    result.append('\n')
                elif escape_char == 'r':
                    result.append('\r')
                elif escape_char == 't':
                    result.append('\t')
                elif escape_char == 'u':
                    # Unicode escape
                    self.pos += 1
                    hex_chars = self.text[self.pos:self.pos+4]
                    if len(hex_chars) < 4:
                        raise ValueError("Ungültige Unicode-Escape-Sequenz")
                    code_point = int(hex_chars, 16)
                    result.append(chr(code_point))
                    self.pos += 3  # +1 kommt am Ende
                else:
                    raise ValueError(f"Ungültige Escape-Sequenz: \\{escape_char}")
                
                self.pos += 1
            else:
                result.append(char)
                self.pos += 1
        
        raise ValueError("String nicht abgeschlossen")
    
    def _parse_number(self) -> Union[int, float]:
        """Parst eine JSON-Zahl."""
        start = self.pos
        
        # Vorzeichen
        if self.pos < self.length and self.text[self.pos] == '-':
            self.pos += 1
        
        # Ganzzahlteil
        if self.pos >= self.length or not self.text[self.pos].isdigit():
            raise ValueError("Ungültige Zahl")
        
        if self.text[self.pos] == '0':
            self.pos += 1
        else:
            while self.pos < self.length and self.text[self.pos].isdigit():
                self.pos += 1
        
        is_float = False
        
        # Dezimalteil
        if self.pos < self.length and self.text[self.pos] == '.':
            is_float = True
            self.pos += 1
            if self.pos >= self.length or not self.text[self.pos].isdigit():
                raise ValueError("Ungültige Zahl nach Dezimalpunkt")
            while self.pos < self.length and self.text[self.pos].isdigit():
                self.pos += 1
        
        # Exponent
        if self.pos < self.length and self.text[self.pos] in 'eE':
            is_float = True
            self.pos += 1
            if self.pos < self.length and self.text[self.pos] in '+-':
                self.pos += 1
            if self.pos >= self.length or not self.text[self.pos].isdigit():
                raise ValueError("Ungültige Zahl im Exponenten")
            while self.pos < self.length and self.text[self.pos].isdigit():
                self.pos += 1
        
        number_str = self.text[start:self.pos]
        
        if is_float:
            return float(number_str)
        else:
            return int(number_str)
    
    def _parse_true(self) -> bool:
        """Parst 'true'."""
        if self.text[self.pos:self.pos+4] == 'true':
            self.pos += 4
            return True
        raise ValueError("Erwartet 'true'")
    
    def _parse_false(self) -> bool:
        """Parst 'false'."""
        if self.text[self.pos:self.pos+5] == 'false':
            self.pos += 5
            return False
        raise ValueError("Erwartet 'false'")
    
    def _parse_null(self) -> None:
        """Parst 'null'."""
        if self.text[self.pos:self.pos+4] == 'null':
            self.pos += 4
            return None
        raise ValueError("Erwartet 'null'")
    
    def _parse_array(self) -> List[Any]:
        """Parst ein JSON-Array."""
        if self.text[self.pos] != '[':
            raise ValueError("Array muss mit [ beginnen")
        
        self.pos += 1
        result = []
        self._skip_whitespace()
        
        # Leeres Array
        if self.pos < self.length and self.text[self.pos] == ']':
            self.pos += 1
            return result
        
        while True:
            result.append(self._parse_value())
            self._skip_whitespace()
            
            if self.pos >= self.length:
                raise ValueError("Array nicht abgeschlossen")
            
            if self.text[self.pos] == ']':
                self.pos += 1
                return result
            elif self.text[self.pos] == ',':
                self.pos += 1
                self._skip_whitespace()
            else:
                raise ValueError(f"Erwartet ',' oder ']', gefunden '{self.text[self.pos]}'")
    
    def _parse_object(self) -> Dict[str, Any]:
        """Parst ein JSON-Object."""
        if self.text[self.pos] != '{':
            raise ValueError("Object muss mit { beginnen")
        
        self.pos += 1
        result = {}
        self._skip_whitespace()
        
        # Leeres Object
        if self.pos < self.length and self.text[self.pos] == '}':
            self.pos += 1
            return result
        
        while True:
            # Parse Key
            self._skip_whitespace()
            if self.pos >= self.length or self.text[self.pos] != '"':
                raise ValueError("Object-Key muss ein String sein")
            
            key = self._parse_string()
            
            # Parse Colon
            self._skip_whitespace()
            if self.pos >= self.length or self.text[self.pos] != ':':
                raise ValueError("Erwartet ':' nach Object-Key")
            self.pos += 1
            
            # Parse Value
            value = self._parse_value()
            result[key] = value
            
            self._skip_whitespace()
            
            if self.pos >= self.length:
                raise ValueError("Object nicht abgeschlossen")
            
            if self.text[self.pos] == '}':
                self.pos += 1
                return result
            elif self.text[self.pos] == ',':
                self.pos += 1
            else:
                raise ValueError(f"Erwartet ',' oder '}}', gefunden '{self.text[self.pos]}'")


class SimpleJSONSerializer:
    """Einfacher JSON-Serializer ohne Verwendung des json-Moduls."""
    
    def __init__(self, indent: int = 2):
        self.indent = indent
    
    def serialize(self, obj: Any, level: int = 0) -> str:
        """Serialisiert Python-Objekt zu JSON."""
        if obj is None:
            return 'null'
        elif isinstance(obj, bool):
            return 'true' if obj else 'false'
        elif isinstance(obj, (int, float)):
            return str(obj)
        elif isinstance(obj, str):
            return self._serialize_string(obj)
        elif isinstance(obj, list):
            return self._serialize_array(obj, level)
        elif isinstance(obj, dict):
            return self._serialize_object(obj, level)
        else:
            raise TypeError(f"Typ {type(obj)} nicht serialisierbar")
    
    def _serialize_string(self, s: str) -> str:
        """Serialisiert String mit Escaping."""
        result = ['"']
        
        for char in s:
            if char == '"':
                result.append('\\"')
            elif char == '\\':
                result.append('\\\\')
            elif char == '\b':
                result.append('\\b')
            elif char == '\f':
                result.append('\\f')
            elif char == '\n':
                result.append('\\n')
            elif char == '\r':
                result.append('\\r')
            elif char == '\t':
                result.append('\\t')
            elif ord(char) < 32:
                result.append(f'\\u{ord(char):04x}')
            else:
                result.append(char)
        
        result.append('"')
        return ''.join(result)
    
    def _serialize_array(self, arr: List[Any], level: int) -> str:
        """Serialisiert Array."""
        if not arr:
            return '[]'
        
        if self.indent == 0:
            # Kompakte Darstellung
            items = [self.serialize(item, level) for item in arr]
            return '[' + ', '.join(items) + ']'
        else:
            # Mit Einrückung
            indent_str = ' ' * (self.indent * (level + 1))
            items = [indent_str + self.serialize(item, level + 1) for item in arr]
            return '[\n' + ',\n'.join(items) + '\n' + ' ' * (self.indent * level) + ']'
    
    def _serialize_object(self, obj: Dict[str, Any], level: int) -> str:
        """Serialisiert Object."""
        if not obj:
            return '{}'
        
        if self.indent == 0:
            # Kompakte Darstellung
            items = [f'{self._serialize_string(k)}: {self.serialize(v, level)}' 
                    for k, v in obj.items()]
            return '{' + ', '.join(items) + '}'
        else:
            # Mit Einrückung
            indent_str = ' ' * (self.indent * (level + 1))
            items = [f'{indent_str}{self._serialize_string(k)}: {self.serialize(v, level + 1)}'
                    for k, v in obj.items()]
            return '{\n' + ',\n'.join(items) + '\n' + ' ' * (self.indent * level) + '}'


# ============================================================================
# YAML PARSER UND SERIALIZER (Vereinfacht, ohne pyyaml)
# ============================================================================

class SimpleYAMLParser:
    """
    Vereinfachter YAML-Parser ohne externe Bibliotheken.
    
    Unterstützt:
    - Mappings (Key: Value)
    - Sequences (- item)
    - Skalare Werte (String, Number, Boolean, Null)
    - Einrückung
    - Kommentare
    
    NICHT unterstützt:
    - Anker/Aliase
    - Multi-line Strings (|, >)
    - Flow-Style
    - Tags
    - Komplexe YAML-Features
    """
    
    def __init__(self, text: str):
        self.lines = text.split('\n')
        self.pos = 0
    
    def parse(self) -> Any:
        """Parst YAML-Text."""
        return self._parse_block(0)
    
    def _parse_block(self, base_indent: int) -> Any:
        """Parst einen Block mit gegebener Basis-Einrückung."""
        result = None
        current_dict = None
        current_list = None
        
        while self.pos < len(self.lines):
            line = self.lines[self.pos]
            
            # Entferne Kommentare
            if '#' in line:
                comment_pos = line.index('#')
                # Prüfe ob # in String (vereinfacht)
                if '"' not in line[:comment_pos] and "'" not in line[:comment_pos]:
                    line = line[:comment_pos]
            
            stripped = line.lstrip()
            
            # Leere Zeile
            if not stripped:
                self.pos += 1
                continue
            
            # Berechne Einrückung
            indent = len(line) - len(stripped)
            
            # Zurück wenn Einrückung kleiner
            if indent < base_indent:
                break
            
            # Überspringe wenn Einrückung ungleich
            if indent > base_indent and result is None:
                self.pos += 1
                continue
            
            # Liste-Element
            if stripped.startswith('- '):
                if current_list is None:
                    current_list = []
                    result = current_list
                
                # Parse Element
                item_text = stripped[2:].strip()
                
                if ':' in item_text and not self._is_in_quotes(item_text, item_text.index(':')):
                    # Dictionary als Listen-Element
                    self.pos += 1
                    nested_dict = self._parse_dict_from_line(item_text, indent + 2)
                    
                    # Prüfe auf nested content
                    if self.pos < len(self.lines):
                        next_indent = self._get_indent(self.lines[self.pos])
                        if next_indent > indent:
                            # Parse nested block
                            nested = self._parse_block(indent + 2)
                            if isinstance(nested, dict) and isinstance(nested_dict, dict):
                                nested_dict.update(nested)
                            elif nested is not None:
                                nested_dict = nested
                    
                    current_list.append(nested_dict)
                else:
                    # Einfacher Wert
                    value = self._parse_value(item_text)
                    self.pos += 1
                    
                    # Prüfe auf nested content
                    if self.pos < len(self.lines):
                        next_indent = self._get_indent(self.lines[self.pos])
                        if next_indent > indent:
                            nested = self._parse_block(indent + 2)
                            if nested is not None:
                                value = nested
                    
                    current_list.append(value)
            
            # Dictionary-Element
            elif ':' in stripped and not self._is_in_quotes(stripped, stripped.index(':')):
                if current_dict is None:
                    current_dict = {}
                    result = current_dict
                
                # Parse Key-Value
                colon_pos = stripped.index(':')
                key = stripped[:colon_pos].strip()
                value_text = stripped[colon_pos+1:].strip()
                
                self.pos += 1
                
                if value_text:
                    # Inline value
                    value = self._parse_value(value_text)
                else:
                    # Nested value
                    if self.pos < len(self.lines):
                        next_indent = self._get_indent(self.lines[self.pos])
                        if next_indent > indent:
                            value = self._parse_block(next_indent)
                        else:
                            value = None
                    else:
                        value = None
                
                current_dict[key] = value
            
            else:
                # Einfacher Wert (sollte nicht vorkommen auf root level)
                self.pos += 1
        
        return result
    
    def _parse_dict_from_line(self, line: str, indent: int) -> Dict[str, Any]:
        """Parst ein Dictionary aus einer Zeile."""
        result = {}
        
        if ':' in line:
            colon_pos = line.index(':')
            key = line[:colon_pos].strip()
            value_text = line[colon_pos+1:].strip()
            
            if value_text:
                result[key] = self._parse_value(value_text)
            else:
                result[key] = None
        
        return result
    
    def _get_indent(self, line: str) -> int:
        """Gibt die Einrückung einer Zeile zurück."""
        return len(line) - len(line.lstrip())
    
    def _is_in_quotes(self, text: str, pos: int) -> bool:
        """Prüft ob Position in Anführungszeichen ist (vereinfacht)."""
        in_single = False
        in_double = False
        
        for i, char in enumerate(text):
            if i >= pos:
                break
            
            if char == '"' and not in_single:
                in_double = not in_double
            elif char == "'" and not in_double:
                in_single = not in_single
        
        return in_single or in_double
    
    def _parse_value(self, text: str) -> Any:
        """Parst einen skalaren Wert."""
        text = text.strip()
        
        if not text:
            return None
        
        # String in Anführungszeichen
        if (text.startswith('"') and text.endswith('"')) or \
           (text.startswith("'") and text.endswith("'")):
            return text[1:-1]
        
        # Boolean
        if text.lower() in ('true', 'yes', 'on'):
            return True
        if text.lower() in ('false', 'no', 'off'):
            return False
        
        # Null
        if text.lower() in ('null', 'none', '~'):
            return None
        
        # Zahl
        try:
            if '.' in text or 'e' in text.lower():
                return float(text)
            else:
                return int(text)
        except ValueError:
            pass
        
        # String ohne Anführungszeichen
        return text


class SimpleYAMLSerializer:
    """Vereinfachter YAML-Serializer."""
    
    def __init__(self, indent: int = 2):
        self.indent = indent
    
    def serialize(self, obj: Any, level: int = 0) -> str:
        """Serialisiert Python-Objekt zu YAML."""
        if obj is None:
            return 'null'
        elif isinstance(obj, bool):
            return 'true' if obj else 'false'
        elif isinstance(obj, (int, float)):
            return str(obj)
        elif isinstance(obj, str):
            return self._serialize_string(obj)
        elif isinstance(obj, list):
            return self._serialize_list(obj, level)
        elif isinstance(obj, dict):
            return self._serialize_dict(obj, level)
        else:
            return str(obj)
    
    def _serialize_string(self, s: str) -> str:
        """Serialisiert String."""
        # Prüfe ob Quotes nötig sind
        if not s:
            return '""'
        
        needs_quotes = False
        
        # Spezielle YAML-Werte
        if s.lower() in ('true', 'false', 'yes', 'no', 'on', 'off', 'null', 'none'):
            needs_quotes = True
        
        # Sonderzeichen
        if any(c in s for c in ':#@&*!|>\'"%{}[]'):
            needs_quotes = True
        
        # Beginnt mit Leerzeichen oder Zahl
        if s[0] in ' \t' or (s[0].isdigit() and s.replace('.', '').replace('-', '').isdigit()):
            needs_quotes = True
        
        # Mehrzeilig
        if '\n' in s:
            # Verwende | für mehrzeilige Strings (vereinfacht)
            lines = s.split('\n')
            indent_str = '  '  # Minimal indent für content
            result = '|\n'
            for line in lines:
                result += indent_str + line + '\n'
            return result.rstrip('\n')
        
        if needs_quotes:
            # Escape doppelte Anführungszeichen
            escaped = s.replace('\\', '\\\\').replace('"', '\\"')
            return f'"{escaped}"'
        
        return s
    
    def _serialize_list(self, lst: List[Any], level: int) -> str:
        """Serialisiert Liste."""
        if not lst:
            return '[]'
        
        indent_str = ' ' * (self.indent * level)
        result = []
        
        for item in lst:
            if isinstance(item, (dict, list)):
                item_str = self.serialize(item, level + 1)
                if isinstance(item, dict) and item:
                    # Dictionary: Erste Zeile ohne Einrückung, Rest mit
                    lines = item_str.split('\n')
                    result.append(f"{indent_str}- {lines[0]}")
                    for line in lines[1:]:
                        result.append(f"{indent_str}  {line}")
                else:
                    result.append(f"{indent_str}- {item_str}")
            else:
                result.append(f"{indent_str}- {self.serialize(item, level + 1)}")
        
        return '\n'.join(result)
    
    def _serialize_dict(self, dct: Dict[str, Any], level: int) -> str:
        """Serialisiert Dictionary."""
        if not dct:
            return '{}'
        
        indent_str = ' ' * (self.indent * level)
        result = []
        
        for key, value in dct.items():
            key_str = str(key)
            
            if isinstance(value, dict) and value:
                result.append(f"{indent_str}{key_str}:")
                value_str = self.serialize(value, level + 1)
                result.append(value_str)
            elif isinstance(value, list) and value:
                result.append(f"{indent_str}{key_str}:")
                value_str = self.serialize(value, level + 1)
                result.append(value_str)
            else:
                value_str = self.serialize(value, level)
                result.append(f"{indent_str}{key_str}: {value_str}")
        
        return '\n'.join(result)


# ============================================================================
# XML PARSER UND SERIALIZER (Vereinfacht, ohne lxml)
# ============================================================================

class SimpleXMLParser:
    """Vereinfachter XML-Parser ohne externe Bibliotheken."""
    
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
    
    def parse(self) -> Dict[str, Any]:
        """Parst XML-Text."""
        self._skip_declaration()
        self._skip_whitespace()
        element = self._parse_element()
        
        return {element['tag']: self._element_to_dict(element)}
    
    def _skip_declaration(self):
        """Überspringt XML-Deklaration."""
        self._skip_whitespace()
        if self.text[self.pos:self.pos+5] == '<?xml':
            end = self.text.find('?>', self.pos)
            if end == -1:
                raise ValueError("XML-Deklaration nicht geschlossen")
            self.pos = end + 2
    
    def _skip_whitespace(self):
        """Überspringt Whitespace."""
        while self.pos < len(self.text) and self.text[self.pos] in ' \t\n\r':
            self.pos += 1
    
    def _skip_comment(self):
        """Überspringt Kommentare."""
        while self.text[self.pos:self.pos+4] == '<!--':
            end = self.text.find('-->', self.pos)
            if end == -1:
                raise ValueError("Kommentar nicht geschlossen")
            self.pos = end + 3
            self._skip_whitespace()
    
    def _parse_element(self) -> Dict[str, Any]:
        """Parst ein XML-Element."""
        self._skip_whitespace()
        self._skip_comment()
        
        if self.text[self.pos] != '<':
            raise ValueError(f"Erwarte '<' an Position {self.pos}")
        
        self.pos += 1
        
        # Parse Tag-Name
        tag_start = self.pos
        while self.pos < len(self.text) and self.text[self.pos] not in ' \t\n\r>/' :
            self.pos += 1
        
        tag = self.text[tag_start:self.pos]
        
        # Parse Attribute (vereinfacht)
        attributes = {}
        self._skip_whitespace()
        
        while self.pos < len(self.text) and self.text[self.pos] not in '>/' :
            attr_name_start = self.pos
            while self.pos < len(self.text) and self.text[self.pos] not in '= \t\n\r':
                self.pos += 1
            
            attr_name = self.text[attr_name_start:self.pos]
            self._skip_whitespace()
            
            if self.pos < len(self.text) and self.text[self.pos] == '=':
                self.pos += 1
                self._skip_whitespace()
                
                quote = self.text[self.pos]
                if quote not in '"\'':
                    raise ValueError("Attributwert muss in Anführungszeichen")
                
                self.pos += 1
                value_start = self.pos
                
                while self.pos < len(self.text) and self.text[self.pos] != quote:
                    self.pos += 1
                
                attr_value = self.text[value_start:self.pos]
                attr_value = html_unescape(attr_value)
                attributes[attr_name] = attr_value
                
                self.pos += 1
                self._skip_whitespace()
        
        # Self-closing tag
        if self.text[self.pos:self.pos+2] == '/>':
            self.pos += 2
            return {
                'tag': tag,
                'attributes': attributes,
                'children': [],
                'text': None
            }
        
        if self.text[self.pos] != '>':
            raise ValueError(f"Erwarte '>' an Position {self.pos}")
        
        self.pos += 1
        
        # Parse Content
        children = []
        text_parts = []
        
        while self.pos < len(self.text):
            self._skip_whitespace()
            
            # Ende-Tag
            if self.text[self.pos:self.pos+2] == '</':
                self.pos += 2
                
                end_tag_start = self.pos
                while self.pos < len(self.text) and self.text[self.pos] != '>':
                    self.pos += 1
                
                end_tag = self.text[end_tag_start:self.pos]
                
                if end_tag != tag:
                    raise ValueError(f"Ende-Tag '{end_tag}' stimmt nicht mit Start-Tag '{tag}' überein")
                
                self.pos += 1
                
                text_content = ''.join(text_parts).strip()
                
                return {
                    'tag': tag,
                    'attributes': attributes,
                    'children': children,
                    'text': text_content if text_content else None
                }
            
            # Kommentar
            elif self.text[self.pos:self.pos+4] == '<!--':
                self._skip_comment()
            
            # Kind-Element
            elif self.text[self.pos] == '<':
                child = self._parse_element()
                children.append(child)
            
            # Text
            else:
                text_start = self.pos
                while self.pos < len(self.text) and self.text[self.pos] != '<':
                    self.pos += 1
                
                text = self.text[text_start:self.pos]
                text = html_unescape(text)
                text_parts.append(text)
        
        raise ValueError(f"Element '{tag}' nicht geschlossen")
    
    def _element_to_dict(self, element: Dict[str, Any]) -> Any:
        """Konvertiert Element-Dict zu Python-Dict."""
        result = {}
        
        # Attribute
        if element['attributes']:
            result['@attributes'] = element['attributes']
        
        # Keine Kinder
        if not element['children']:
            text = element['text']
            if not text:
                return result if result else None
            if result:
                result['#text'] = text
                return result
            return text
        
        # Gruppiere Kinder nach Tag
        child_dict: Dict[str, List] = {}
        for child in element['children']:
            tag = child['tag']
            child_data = self._element_to_dict(child)
            
            if tag not in child_dict:
                child_dict[tag] = []
            child_dict[tag].append(child_data)
        
        # Konvertiere Single-Item-Listen
        for key, value in child_dict.items():
            if len(value) == 1:
                result[key] = value[0]
            else:
                result[key] = value
        
        # Text
        if element['text'] and element['text'].strip():
            result['#text'] = element['text'].strip()
        
        return result


class SimpleXMLSerializer:
    """Vereinfachter XML-Serializer."""
    
    def __init__(self, indent: int = 2):
        self.indent = indent
    
    def serialize(self, data: Dict[str, Any]) -> str:
        """Serialisiert Python-Dict zu XML."""
        result = ['<?xml version="1.0" encoding="UTF-8"?>']
        
        if len(data) == 1:
            root_tag = list(data.keys())[0]
            root_data = data[root_tag]
        else:
            root_tag = 'root'
            root_data = data
        
        element_str = self._serialize_element(root_tag, root_data, 0)
        result.append(element_str)
        
        return '\n'.join(result)
    
    def _serialize_element(self, tag: str, data: Any, level: int) -> str:
        """Serialisiert ein Element."""
        indent_str = ' ' * (self.indent * level)
        
        if data is None:
            return f"{indent_str}<{tag}/>"
        
        if isinstance(data, (str, int, float, bool)):
            escaped = html_escape(str(data))
            return f"{indent_str}<{tag}>{escaped}</{tag}>"
        
        if isinstance(data, list):
            result = []
            for item in data:
                result.append(self._serialize_element(tag, item, level))
            return '\n'.join(result)
        
        if isinstance(data, dict):
            # Sammle Attribute und Elemente
            attributes = data.get('@attributes', {})
            text = data.get('#text', None)
            
            # Start-Tag
            attr_str = ''
            if attributes:
                attr_parts = [f'{k}="{html_escape(str(v))}"' for k, v in attributes.items()]
                attr_str = ' ' + ' '.join(attr_parts)
            
            result = [f"{indent_str}<{tag}{attr_str}>"]
            
            # Text
            if text:
                result[0] = result[0][:-1] + f">{html_escape(str(text))}"
            
            # Kind-Elemente
            has_children = False
            for key, value in data.items():
                if key in ('@attributes', '#text'):
                    continue
                
                has_children = True
                
                if isinstance(value, list):
                    for item in value:
                        child_str = self._serialize_element(key, item, level + 1)
                        result.append(child_str)
                else:
                    child_str = self._serialize_element(key, value, level + 1)
                    result.append(child_str)
            
            # Ende-Tag
            if has_children or text:
                result.append(f"{indent_str}</{tag}>")
            else:
                # Empty element
                if result[0].endswith('>'):
                    result[0] = result[0][:-1] + '/>'
                else:
                    result.append(f"</{tag}>")
            
            return '\n'.join(result)
        
        return f"{indent_str}<{tag}/>"


# ============================================================================
# KONVERTER-KLASSE
# ============================================================================

class ManualDataConverter:
    """Konverter ohne externe Bibliotheken."""
    
    def load_json(self, filepath: str) -> Any:
        """Lädt JSON-Datei."""
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        parser = SimpleJSONParser(content)
        return parser.parse()
    
    def save_json(self, data: Any, filepath: str, indent: int = 2) -> None:
        """Speichert als JSON."""
        serializer = SimpleJSONSerializer(indent=indent)
        content = serializer.serialize(data)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def load_yaml(self, filepath: str) -> Any:
        """Lädt YAML-Datei (vereinfacht)."""
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        parser = SimpleYAMLParser(content)
        return parser.parse()
    
    def save_yaml(self, data: Any, filepath: str, indent: int = 2) -> None:
        """Speichert als YAML."""
        serializer = SimpleYAMLSerializer(indent=indent)
        content = serializer.serialize(data)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def load_xml(self, filepath: str) -> Dict[str, Any]:
        """Lädt XML-Datei."""
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        parser = SimpleXMLParser(content)
        return parser.parse()
    
    def save_xml(self, data: Dict[str, Any], filepath: str, indent: int = 2) -> None:
        """Speichert als XML."""
        serializer = SimpleXMLSerializer(indent=indent)
        content = serializer.serialize(data)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def convert(self, input_file: str, output_file: str) -> None:
        """Konvertiert zwischen Formaten."""
        from pathlib import Path
        
        input_ext = Path(input_file).suffix.lstrip('.')
        output_ext = Path(output_file).suffix.lstrip('.')
        
        print(f"Lade {input_ext.upper()}: {input_file}")
        
        # Lade Daten
        if input_ext in ('yaml', 'yml'):
            data = self.load_yaml(input_file)
        elif input_ext == 'json':
            data = self.load_json(input_file)
        elif input_ext == 'xml':
            data = self.load_xml(input_file)
        else:
            raise ValueError(f"Nicht unterstütztes Format: {input_ext}")
        
        print(f"Speichere als {output_ext.upper()}: {output_file}")
        
        # Speichere Daten
        if output_ext in ('yaml', 'yml'):
            self.save_yaml(data, output_file)
        elif output_ext == 'json':
            self.save_json(data, output_file)
        elif output_ext == 'xml':
            self.save_xml(data, output_file)
        else:
            raise ValueError(f"Nicht unterstütztes Format: {output_ext}")
        
        print("✓ Konvertierung erfolgreich!")


# ============================================================================
# HAUPTPROGRAMM
# ============================================================================

def main():
    """Hauptfunktion."""
    print("=" * 70)
    print("  YAML / JSON / XML Konverter")
    print("  OHNE externe Bibliotheken (nur Python Standard-Library)")
    print("=" * 70)
    print()
    print("HINWEIS: Dies ist eine vereinfachte Implementierung zu")
    print("         Demonstrationszwecken. Für Produktion verwenden")
    print("         Sie etablierte Bibliotheken!")
    print()
    
    if len(sys.argv) > 2:
        # Kommandozeilen-Modus
        converter = ManualDataConverter()
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        
        try:
            converter.convert(input_file, output_file)
        except Exception as e:
            print(f"FEHLER: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)
    else:
        print("Verwendung:")
        print("  python converter_without_libs.py <input_file> <output_file>")
        print()
        print("Beispiele:")
        print("  python converter_without_libs.py data.yaml data.json")
        print("  python converter_without_libs.py data.json data.xml")
        print("  python converter_without_libs.py data.xml data.yaml")


if __name__ == '__main__':
    main()
