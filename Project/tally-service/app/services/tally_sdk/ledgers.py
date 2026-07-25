from .client import TallyClient
from .xml_builder import TallyXMLBuilder
from .parser import TallyParser

class LedgerService:
    def __init__(self, client: TallyClient = None):
        self.client = client or TallyClient()

    async def get_ledgers(self) -> list:
        xml_req = TallyXMLBuilder.build_ledgers_request()
        raw_xml = await self.client.send_xml(xml_req)
        parsed = TallyParser.parse_to_dict(raw_xml)
        try:
            body = parsed.get("ENVELOPE", {}).get("BODY", {})
            data = body.get("DATA", {})
            
            # Search dynamically through dictionary keys (case-insensitive or exact)
            for k, v in data.items():
                if isinstance(v, list):
                    return v
                if isinstance(v, dict):
                    for sub_k, sub_v in v.items():
                        if isinstance(sub_v, list):
                            return sub_v
                        if isinstance(sub_v, dict):
                            return [sub_v]
            return []
        except Exception:
            return []