import httpx
import asyncio

async def test_assistant():
    url = "http://localhost:8000/api/v1/tally/ask-assistant"
    params = {"question": "What are our loan approval rules and do we have any daybook records?"}
    async with httpx.AsyncClient(timeout=180.0) as client:
        print("Asking OfficeAI Assistant...")
        resp = await client.post(url, params=params)
        print(resp.json())

if __name__ == "__main__":
    asyncio.run(test_assistant())