from .client import TallyClient
from .xml_builder import TallyXMLBuilder
from .parser import TallyParser

class CompanyService:
    def __init__(self, client: TallyClient = None):
        self.client = client or TallyClient()

    async def get_company(self) -> dict:
        xml_req = TallyXMLBuilder.build_company_request()
        raw_xml = await self.client.send_xml(xml_req)
        parsed = TallyParser.parse_to_dict(raw_xml)
        try:
            body = parsed.get("ENVELOPE", {}).get("BODY", {})
            data = body.get("DATA", {})
            return data.get("COMPANYDETAILS", {})
        except Exception:
            return parsed