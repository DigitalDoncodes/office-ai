import xmltodict
import re

class TallyXMLBuilder:
    @staticmethod
    def get_daybook_xml(from_date: str = "20260401", to_date: str = "20260725") -> str:
        return f"""<ENVELOPE>
    <HEADER>
        <VERSION>1</VERSION>
        <TALLYREQUEST>Export</TALLYREQUEST>
        <TYPE>Data</TYPE>
        <ID>DayBook</ID>
    </HEADER>
    <BODY>
        <DESC>
            <STATICVARIABLES>
                <SVEXPORTFORMAT>$$SysName:XML</SVEXPORTFORMAT>
                <SVFROMDATE TYPE='DATE'>{from_date}</SVFROMDATE>
                <SVTODATE TYPE='DATE'>{to_date}</SVTODATE>
            </STATICVARIABLES>
        </DESC>
    </BODY>
</ENVELOPE>"""

class TallyXMLParser:
    @staticmethod
    def sanitize_xml(xml_str: str) -> str:
        # Strip illegal control characters
        control_chars_re = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]')
        cleaned = control_chars_re.sub('', xml_str)
        
        # Remove or neutralize invalid numeric character references like &#x0; through &#x8; etc.
        def clean_entity(match):
            entity = match.group(0)
            try:
                # Check numeric value
                if entity.startswith('&#x'):
                    val = int(entity[3:-1], 16)
                else:
                    val = int(entity[2:-1], 10)
                # XML 1.0 valid characters check
                if val == 0x9 or val == 0xA or val == 0xD or (0x20 <= val <= 0xD7FF) or (0xE000 <= val <= 0xFFFD) or (0x10000 <= val <= 0x10FFFF):
                    return entity
            except ValueError:
                pass
            return ''

        cleaned = re.sub(r'&#x[0-9a-fA-F]+;|&#[0-9]+;', clean_entity, cleaned)
        
        # Replace unescaped ampersands
        cleaned = re.sub(r'&(?![A-Za-z0-9#]+;)', '&amp;', cleaned)
        return cleaned

    @staticmethod
    def parse_response(raw_content: str | bytes) -> dict:
        if isinstance(raw_content, bytes):
            for enc in ('utf-8', 'utf-16', 'latin-1', 'cp1252'):
                try:
                    xml_str = raw_content.decode(enc)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                xml_str = raw_content.decode('utf-8', errors='ignore')
        else:
            xml_str = raw_content

        clean_xml = TallyXMLParser.sanitize_xml(xml_str)

        try:
            return xmltodict.parse(clean_xml)
        except Exception as e:
            raise ValueError(f"Failed to parse XML response from Tally: {e}")