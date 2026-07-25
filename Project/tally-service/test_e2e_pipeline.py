import asyncio
import httpx

async def test_e2e_flow():
    base_url = "http://localhost:8000"
    async with httpx.AsyncClient(timeout=180.0) as client:
        print("1. Probing Tally Microservice Health...")
        resp = await client.get(f"{base_url}/health")
        print(f"Health Response: {resp.json()}")
        
        print("\n2. Fetching Tally DayBook via REST API...")
        daybook_resp = await client.get(f"{base_url}/api/v1/tally/daybook?from_date=20260401&to_date=20260725")
        print(f"DayBook Status Code: {daybook_resp.status_code}")
        print(f"DayBook Summary: {daybook_resp.json()}")
        
        print("\n3. Testing Local AI Analysis (Gemma3:4b) with Tally Data (Waiting for local inference)...")
        ai_resp = await client.post(
            f"{base_url}/api/v1/tally/analyze-daybook",
            params={"from_date": "20260401", "to_date": "20260725", "model": "gemma3:4b"}
        )
        print(f"AI Analysis Status Code: {ai_resp.status_code}")
        print("AI Response Payload:")
        print(ai_resp.json())

if __name__ == "__main__":
    asyncio.run(test_e2e_flow())