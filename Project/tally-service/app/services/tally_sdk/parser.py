import re
import xmltodict
from .exceptions import TallyInvalidResponseError

class TallyParser:
    @staticmethod
    def sanitize_xml(raw_xml: str) -> str:
        cleaned = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', raw_xml)
        cleaned = re.sub(r'&#x[0-9a-fA-F]+;', '', cleaned)
        cleaned = re.sub(r'&#[0-9]+;', '', cleaned)
        return cleaned

    @classmethod
    def parse_to_dict(cls, raw_xml: str) -> dict:
        try:
            sanitized = cls.sanitize_xml(raw_xml)
            return xmltodict.parse(sanitized)
        except Exception as e:
            raise TallyInvalidResponseError(f"Failed to parse XML response from Tally: {e}") from e