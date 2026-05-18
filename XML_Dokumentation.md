# XML - Ausführliche Dokumentation

## 📌 Grundlagen

**XML** steht für "eXtensible Markup Language".

### Hauptmerkmale
- Markup-Sprache für hierarchische Datenstrukturen
- Selbstbeschreibend durch Tags
- Erweiterbar und anpassbar
- Strikte Syntaxregeln
- Text-basiert und plattformunabhängig
- Dateiendung: `.xml`
- MIME-Type: `application/xml` oder `text/xml`

### Geschichte
- Entwickelt vom W3C (World Wide Web Consortium)
- Veröffentlicht 1998
- Vereinfachung von SGML
- Weit verbreitet in Enterprise-Systemen

## 🎯 Syntax und Formatierung

### 1. Grundlegende Syntax

#### XML-Deklaration
```xml
<?xml version="1.0" encoding="UTF-8"?>
```

**Optionale Attribute:**
```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
```

- `version`: XML-Version (meist "1.0" oder "1.1")
- `encoding`: Zeichenkodierung (UTF-8, UTF-16, ISO-8859-1, etc.)
- `standalone`: "yes" oder "no" (externe Deklarationen)

#### Dokumentstruktur
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!-- Root-Element (erforderlich) -->
<dokument>
  <inhalt>Daten</inhalt>
</dokument>
```

**Wichtige Regeln:**
- Genau ein Root-Element
- Alle Tags müssen geschlossen werden
- Tags sind case-sensitive
- Korrekte Verschachtelung erforderlich

### 2. Elemente

#### Element-Syntax
```xml
<!-- Element mit Inhalt -->
<element>Inhalt</element>

<!-- Leeres Element (zwei Schreibweisen) -->
<leer></leer>
<leer/>

<!-- Element mit Kind-Elementen -->
<eltern>
  <kind1>Wert</kind1>
  <kind2>Wert</kind2>
</eltern>

<!-- Gemischter Inhalt -->
<absatz>
  Dies ist <wichtig>wichtiger</wichtig> Text.
</absatz>
```

#### Namensregeln für Tags
```xml
<!-- ✅ Erlaubt -->
<element>...</element>
<element123>...</element123>
<element_name>...</element_name>
<element-name>...</element-name>
<element.name>...</element.name>
<Element>...</Element>

<!-- ❌ Nicht erlaubt -->
<123element>...</123element>  <!-- Darf nicht mit Zahl beginnen -->
<-element>...</-element>      <!-- Darf nicht mit - beginnen -->
<.element>...</.element>      <!-- Darf nicht mit . beginnen -->
<element name>...</element name>  <!-- Keine Leerzeichen -->
<element&name>...</element&name>  <!-- Keine Sonderzeichen -->
```

**Reservierte Namen:**
- Tags dürfen nicht mit "xml", "XML", etc. beginnen (reserviert)

### 3. Attribute

```xml
<!-- Einfache Attribute -->
<person name="Max" alter="30"/>

<!-- Mehrere Attribute -->
<buch 
  titel="XML Grundlagen" 
  autor="Maria Müller" 
  jahr="2026" 
  isbn="978-3-16-148410-0"/>

<!-- Attribute mit Anführungszeichen -->
<element attr1="doppelt" attr2='einfach'/>

<!-- Escape in Attributen -->
<link url="https://example.com?param1=a&amp;param2=b"/>
```

**Attribut-Regeln:**
- Attribute gehören zum öffnenden Tag
- Format: `name="wert"`
- Wert muss in Anführungszeichen (doppelt oder einfach)
- Jeder Attributname nur einmal pro Element
- Reihenfolge der Attribute ist nicht signifikant

**Attribute vs. Kind-Elemente:**
```xml
<!-- Als Attribut -->
<person name="Max" alter="30"/>

<!-- Als Kind-Elemente -->
<person>
  <name>Max</name>
  <alter>30</alter>
</person>
```

### 4. Kommentare

```xml
<!-- Dies ist ein Kommentar -->

<!-- 
  Mehrzeiliger
  Kommentar
-->

<element>
  <!-- Kommentar zwischen Elementen -->
  <kind>Wert</kind>
</element>

<!-- ❌ Nicht erlaubt: Doppelte Bindestriche -->
<!-- Dies -- ist -- ungültig -->

<!-- ✅ Korrekt -->
<!-- Dies - ist - gültig -->
```

**Kommentar-Regeln:**
- `<!--` Beginn, `-->` Ende
- Keine doppelten Bindestriche `--` im Inhalt
- Können überall außer vor XML-Deklaration stehen
- Können nicht verschachtelt werden

### 5. CDATA Sections

```xml
<skript>
<![CDATA[
  function beispiel() {
    if (x < 10 && y > 5) {
      return x + y;
    }
  }
]]>
</skript>

<html>
<![CDATA[
  <p>Dies wird nicht als XML geparst</p>
  <div>Keine Escape-Zeichen nötig: < > & " '</div>
]]>
</html>
```

**CDATA Verwendung:**
- Für Text mit vielen Sonderzeichen
- Code-Snippets (JavaScript, SQL, etc.)
- HTML-Inhalte in XML
- Beginnt mit `<![CDATA[` und endet mit `]]>`

## 📊 Datentypen und Inhalte

### 1. Text-Inhalte

```xml
<!-- Einfacher Text -->
<name>Max Mustermann</name>

<!-- Text mit Leerzeichen -->
<adresse>Hauptstraße 123, 10115 Berlin</adresse>

<!-- Mehrzeiliger Text -->
<beschreibung>
  Dies ist eine längere
  Beschreibung über mehrere
  Zeilen.
</beschreibung>

<!-- Leerer Text -->
<leer></leer>
<auch_leer/>
```

### 2. Escape-Sequenzen (Entity References)

```xml
<text>
  <!-- Erforderliche Escapes -->
  Kleiner als: &lt;
  Größer als: &gt;
  Ampersand: &amp;
  Anführungszeichen: &quot;
  Apostroph: &apos;
  
  <!-- In Attributen -->
  <link title="A &amp; B" href="page.html?x=1&amp;y=2"/>
</text>
```

**Standard-Entities:**
| Entity | Zeichen | Dezimal | Hex |
|--------|---------|---------|-----|
| `&lt;` | `<` | `&#60;` | `&#x3C;` |
| `&gt;` | `>` | `&#62;` | `&#x3E;` |
| `&amp;` | `&` | `&#38;` | `&#x26;` |
| `&quot;` | `"` | `&#34;` | `&#x22;` |
| `&apos;` | `'` | `&#39;` | `&#x27;` |

**Unicode-Zeichen:**
```xml
<unicode>
  <!-- Dezimal -->
  Copyright: &#169;
  Euro: &#8364;
  
  <!-- Hexadezimal -->
  Copyright: &#xA9;
  Euro: &#x20AC;
  Herz: &#x2665;
  
  <!-- Direkt (bei UTF-8) -->
  <direkt>© € ♥ 日本語</direkt>
</unicode>
```

### 3. Numerische Werte

XML hat keine nativen Datentypen. Alle Werte sind Strings:

```xml
<zahlen>
  <!-- Als String gespeichert -->
  <integer>42</integer>
  <float>3.14</float>
  <negativ>-17</negativ>
  <exponential>1.23e10</exponential>
</zahlen>
```

### 4. Boolean-Werte

```xml
<booleans>
  <!-- Verschiedene Konventionen -->
  <aktiv>true</aktiv>
  <inaktiv>false</inaktiv>
  
  <!-- Numerisch -->
  <an>1</an>
  <aus>0</aus>
  
  <!-- Wortbasiert -->
  <enabled>yes</enabled>
  <disabled>no</disabled>
</booleans>
```

### 5. Datum und Zeit

```xml
<zeitangaben>
  <!-- ISO 8601 empfohlen -->
  <datum>2026-05-18</datum>
  <zeit>14:30:00</zeit>
  <datetime>2026-05-18T14:30:00</datetime>
  <datetime_zone>2026-05-18T14:30:00+02:00</datetime_zone>
  <datetime_utc>2026-05-18T12:30:00Z</datetime_utc>
  
  <!-- Andere Formate möglich -->
  <datum_de>18.05.2026</datum_de>
  <datum_us>05/18/2026</datum_us>
</zeitangaben>
```

### 6. Listen und Arrays

```xml
<!-- Liste als wiederholte Elemente -->
<einkaufsliste>
  <artikel>Milch</artikel>
  <artikel>Brot</artikel>
  <artikel>Eier</artikel>
</einkaufsliste>

<!-- Oder mit Wrapper -->
<liste>
  <artikel>
    <name>Milch</name>
    <menge>1</menge>
  </artikel>
  <artikel>
    <name>Brot</name>
    <menge>2</menge>
  </artikel>
</liste>
```

### 7. Komplexe Strukturen

```xml
<unternehmen>
  <name>TechCorp</name>
  <gründungsjahr>2010</gründungsjahr>
  <mitarbeiter>
    <person id="1">
      <name>Alice Schmidt</name>
      <position>CEO</position>
      <kontakt>
        <email>alice@example.com</email>
        <telefon>+49 123 456789</telefon>
      </kontakt>
      <projekte>
        <projekt>Projekt A</projekt>
        <projekt>Projekt B</projekt>
      </projekte>
    </person>
    <person id="2">
      <name>Bob Müller</name>
      <position>CTO</position>
      <kontakt>
        <email>bob@example.com</email>
        <telefon>+49 123 456790</telefon>
      </kontakt>
    </person>
  </mitarbeiter>
</unternehmen>
```

## 🔧 Erweiterte Features

### 1. Namespaces (Namensräume)

```xml
<!-- Namespace-Deklaration -->
<root xmlns="http://example.com/default">
  <element>Standard-Namespace</element>
</root>

<!-- Mit Prefix -->
<root xmlns:custom="http://example.com/custom">
  <custom:element>Mit Prefix</custom:element>
</root>

<!-- Mehrere Namespaces -->
<root 
  xmlns:html="http://www.w3.org/1999/xhtml"
  xmlns:svg="http://www.w3.org/2000/svg">
  
  <html:p>Ein HTML-Paragraph</html:p>
  <svg:circle cx="50" cy="50" r="40"/>
</root>

<!-- Standard + Custom Namespace -->
<config 
  xmlns="http://example.com/config"
  xmlns:ext="http://example.com/extensions">
  
  <name>Standard-Namespace</name>
  <ext:option>Erweiterungs-Namespace</ext:option>
</config>
```

### 2. Processing Instructions (PI)

```xml
<?xml version="1.0"?>

<!-- Stylesheet-Verknüpfung -->
<?xml-stylesheet type="text/xsl" href="style.xsl"?>
<?xml-stylesheet type="text/css" href="style.css"?>

<!-- Benutzerdefinierte PI -->
<?custom-app instruction="wert"?>

<dokument>
  <inhalt>...</inhalt>
</dokument>
```

### 3. Document Type Definition (DTD)

```xml
<?xml version="1.0"?>
<!DOCTYPE note [
  <!ELEMENT note (to,from,heading,body)>
  <!ELEMENT to (#PCDATA)>
  <!ELEMENT from (#PCDATA)>
  <!ELEMENT heading (#PCDATA)>
  <!ELEMENT body (#PCDATA)>
]>

<note>
  <to>Max</to>
  <from>Anna</from>
  <heading>Erinnerung</heading>
  <body>Meeting morgen um 10 Uhr</body>
</note>
```

**Externe DTD:**
```xml
<?xml version="1.0"?>
<!DOCTYPE note SYSTEM "note.dtd">
<note>...</note>
```

### 4. XML Schema (XSD)

XML Schema bietet erweiterte Validierung:

```xml
<?xml version="1.0"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  
  <xs:element name="person">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="name" type="xs:string"/>
        <xs:element name="alter" type="xs:integer"/>
        <xs:element name="email" type="xs:string" minOccurs="0"/>
      </xs:sequence>
      <xs:attribute name="id" type="xs:integer" use="required"/>
    </xs:complexType>
  </xs:element>
  
</xs:schema>
```

**Verwendung:**
```xml
<?xml version="1.0"?>
<person 
  id="1"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:noNamespaceSchemaLocation="person.xsd">
  
  <name>Max Mustermann</name>
  <alter>30</alter>
  <email>max@example.com</email>
</person>
```

### 5. XPath (Abfragesprache)

XPath ermöglicht Navigation und Abfragen:

```xml
<bücher>
  <buch id="1">
    <titel>XML Grundlagen</titel>
    <autor>Maria Müller</autor>
    <preis>29.99</preis>
  </buch>
  <buch id="2">
    <titel>Fortgeschrittenes XML</titel>
    <autor>Hans Schmidt</autor>
    <preis>39.99</preis>
  </buch>
</bücher>
```

**XPath-Beispiele:**
- `/bücher/buch` - Alle Buch-Elemente
- `/bücher/buch[1]` - Erstes Buch
- `/bücher/buch[@id='2']` - Buch mit id=2
- `//titel` - Alle Titel (beliebige Tiefe)
- `/bücher/buch[preis>30]` - Bücher über 30

### 6. XSLT (Transformation)

XSLT transformiert XML in andere Formate:

```xml
<?xml version="1.0"?>
<xsl:stylesheet version="1.0" 
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  
  <xsl:template match="/">
    <html>
      <body>
        <h2>Bücherliste</h2>
        <table>
          <tr>
            <th>Titel</th>
            <th>Autor</th>
          </tr>
          <xsl:for-each select="bücher/buch">
            <tr>
              <td><xsl:value-of select="titel"/></td>
              <td><xsl:value-of select="autor"/></td>
            </tr>
          </xsl:for-each>
        </table>
      </body>
    </html>
  </xsl:template>
  
</xsl:stylesheet>
```

## 📏 Formatierungsregeln und Best Practices

### 1. Einrückung

```xml
<?xml version="1.0" encoding="UTF-8"?>
<root>
  <ebene1>
    <ebene2>
      <ebene3>Wert</ebene3>
    </ebene2>
  </ebene1>
</root>
```

**Empfehlungen:**
- 2 oder 4 Leerzeichen pro Ebene
- Konsistente Einrückung
- Keine Tabs (oder nur Tabs, nicht mischen)

### 2. Attribute vs. Elemente

**Als Attribute (geeignet für):**
```xml
<person id="123" typ="mitarbeiter"/>
```
- Metadaten
- IDs und Referenzen
- Einfache, atomare Werte
- Werte ohne Struktur

**Als Elemente (geeignet für):**
```xml
<person>
  <name>
    <vorname>Max</vorname>
    <nachname>Mustermann</nachname>
  </name>
  <adresse>
    <strasse>Hauptstraße 1</strasse>
    <stadt>Berlin</stadt>
  </adresse>
</person>
```
- Strukturierte Daten
- Wiederholbare Werte
- Große Textmengen
- Zukünftige Erweiterbarkeit

### 3. Namenskonventionen

```xml
<!-- camelCase -->
<personInfo>
  <firstName>Max</firstName>
  <lastName>Mustermann</lastName>
</personInfo>

<!-- kebab-case -->
<person-info>
  <first-name>Max</first-name>
  <last-name>Mustermann</last-name>
</person-info>

<!-- snake_case -->
<person_info>
  <first_name>Max</first_name>
  <last_name>Mustermann</last_name>
</person_info>

<!-- PascalCase -->
<PersonInfo>
  <FirstName>Max</FirstName>
  <LastName>Mustermann</LastName>
</PersonInfo>
```

**Empfehlung:** Konsistenz innerhalb eines Projekts

### 4. Whitespace-Handling

```xml
<text>
  Dies ist Text
  mit Whitespace
</text>
<!-- Parser könnte Whitespace normalisieren -->

<text>Dies ist Text mit Whitespace</text>
<!-- Besser: alles auf einer Zeile -->

<beschreibung><![CDATA[
  Dies behält
  exaktes Whitespace
]]></beschreibung>
```

## ⚠️ Häufige Fehler und Fallstricke

### 1. Nicht geschlossene Tags
```xml
<!-- ❌ Falsch -->
<element>
  <kind>Wert</kind>
<!-- Tag nicht geschlossen! -->

<!-- ✅ Richtig -->
<element>
  <kind>Wert</kind>
</element>
```

### 2. Falsche Verschachtelung
```xml
<!-- ❌ Falsch -->
<outer><inner>Wert</outer></inner>

<!-- ✅ Richtig -->
<outer><inner>Wert</inner></outer>
```

### 3. Fehlende Escape-Zeichen
```xml
<!-- ❌ Falsch -->
<formel>wenn x < 10 && y > 5</formel>

<!-- ✅ Richtig -->
<formel>wenn x &lt; 10 &amp;&amp; y &gt; 5</formel>

<!-- ✅ Oder CDATA -->
<formel><![CDATA[wenn x < 10 && y > 5]]></formel>
```

### 4. Case-Sensitivity
```xml
<!-- ❌ Falsch -->
<Person>Max</person>

<!-- ✅ Richtig -->
<Person>Max</Person>
```

### 5. Mehrere Root-Elemente
```xml
<!-- ❌ Falsch -->
<element1>Wert</element1>
<element2>Wert</element2>

<!-- ✅ Richtig -->
<root>
  <element1>Wert</element1>
  <element2>Wert</element2>
</root>
```

### 6. Ungültige Zeichen in Tag-Namen
```xml
<!-- ❌ Falsch -->
<123element>Wert</123element>
<element name>Wert</element name>

<!-- ✅ Richtig -->
<element123>Wert</element123>
<element_name>Wert</element_name>
```

### 7. Attribute ohne Anführungszeichen
```xml
<!-- ❌ Falsch -->
<element attribut=wert/>

<!-- ✅ Richtig -->
<element attribut="wert"/>
```

## 🔍 XML Technologien und Standards

### Verwandte Technologien
- **DTD** - Document Type Definition (Validierung)
- **XSD** - XML Schema Definition (erweiterte Validierung)
- **XPath** - Abfragesprache
- **XQuery** - Erweiterte Abfragesprache
- **XSLT** - Transformation
- **XLink** - Verlinkung
- **XPointer** - Fragmentidentifikation
- **SAX** - Simple API for XML (ereignisbasiertes Parsing)
- **DOM** - Document Object Model (baumbasiertes Parsing)
- **StAX** - Streaming API for XML

### Bekannte XML-Anwendungen
- **XHTML** - HTML als XML
- **SVG** - Scalable Vector Graphics
- **MathML** - Mathematische Formeln
- **RSS/Atom** - Web-Feeds
- **SOAP** - Web Service Protocol
- **WSDL** - Web Service Description
- **DocBook** - Technische Dokumentation
- **Office Open XML** - Microsoft Office-Dateien (.docx, .xlsx)
- **ODF** - Open Document Format
- **Android Layouts** - UI-Beschreibung
- **Maven POM** - Build-Konfiguration

## 📚 XML Datentypen (XSD Schema)

XSD definiert viele eingebaute Datentypen:

### Primitive Typen
| Typ | Beschreibung | Beispiel |
|-----|--------------|----------|
| `string` | Zeichenkette | `"Hello"` |
| `boolean` | Wahrheitswert | `true`, `false` |
| `decimal` | Dezimalzahl | `3.14` |
| `float` | Gleitkomma | `1.23E-4` |
| `double` | Doppelte Genauigkeit | `1.23E+10` |
| `duration` | Zeitdauer | `P1Y2M3DT10H30M` |
| `dateTime` | Datum und Zeit | `2026-05-18T14:30:00` |
| `time` | Zeit | `14:30:00` |
| `date` | Datum | `2026-05-18` |
| `hexBinary` | Hex-kodiert | `48656C6C6F` |
| `base64Binary` | Base64-kodiert | `SGVsbG8=` |
| `anyURI` | URI | `https://example.com` |

### Abgeleitete Typen
| Typ | Beschreibung | Beispiel |
|-----|--------------|----------|
| `integer` | Ganzzahl | `42` |
| `positiveInteger` | Positive Ganzzahl | `1`, `2`, `3` |
| `negativeInteger` | Negative Ganzzahl | `-1`, `-2` |
| `nonNegativeInteger` | Nicht-negative | `0`, `1`, `2` |
| `nonPositiveInteger` | Nicht-positive | `0`, `-1`, `-2` |
| `long` | Long Integer | `-9223372036854775808` bis `9223372036854775807` |
| `int` | Integer | `-2147483648` bis `2147483647` |
| `short` | Short Integer | `-32768` bis `32767` |
| `byte` | Byte | `-128` bis `127` |

## 🎓 Verwendungsempfehlungen

**XML eignet sich besonders für:**
- Komplexe Dokumentenstrukturen
- Datenaustausch zwischen Enterprise-Systemen
- Konfigurationen mit Validierung
- Daten mit Metainformationen
- Web Services (SOAP)
- Office-Dokumente
- Wenn DTD/XSD-Validierung erforderlich
- Gemischter Inhalt (Text + Markup)

**XML ist weniger geeignet für:**
- REST APIs (JSON besser)
- Einfache Konfigurationen (YAML besser)
- Performance-kritische Anwendungen (binäre Formate)
- Menschliche Lesbarkeit (YAML besser)
- Große Datenmengen (ineffizient)
- JavaScript-Frontend (JSON nativer)

---

[← Zurück zu JSON](JSON_Dokumentation.md) | [Weiter zum Vergleich →](Vergleich_und_Fazit.md) | [Zur Übersicht](README.md)
