from .client import TallyClient
from .parser import TallyParser

class ReportService:
    def __init__(self, client: TallyClient = None):
        self.client = client or TallyClient()

    async def execute_custom_report(self, xml_payload: str) -> dict:
        raw_xml = await self.client.send_xml(xml_payload)
        return TallyParser.parse_to_dict(raw_xml)