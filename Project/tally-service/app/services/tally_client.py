import httpx
from app.config import settings

class TallyClient:
    @staticmethod
    async def send_xml_request(xml_payload: str) -> str:
        async with httpx.AsyncClient(timeout=15.0) as client:
            try:
                response = await client.post(
                    settings.tally_connector_url,
                    content=xml_payload,
                    headers={"Content-Type": "application/xml"}
                )
                response.raise_for_status()
                # Return raw text
                return response.text
            except httpx.RequestError as e:
                raise ConnectionError(f"Failed to connect to Tally connector at {settings.tally_connector_url}: {e}")