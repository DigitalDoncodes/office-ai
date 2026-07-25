import httpx
from .exceptions import TallyConnectionError, TallyInvalidResponseError

class TallyClient:
    def __init__(self, base_url: str = "http://localhost:9001", timeout: float = 60.0):
        self.base_url = base_url
        self.timeout = timeout

    async def send_xml(self, xml_payload: str) -> str:
        """Sends raw XML to the Tally connector proxy and returns the raw XML string response."""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    self.base_url,
                    content=xml_payload.encode("utf-8"),
                    headers={"Content-Type": "application/xml; charset=utf-8"}
                )
                if response.status_code != 200:
                    raise TallyConnectionError(
                        f"Tally connector returned status code {response.status_code}: {response.text}"
                    )
                return response.text
        except httpx.RequestError as e:
            raise TallyConnectionError(
                f"Failed to connect to Tally proxy at {self.base_url}. Ensure tally-connector.exe is running. Details: {e}"
            ) from e