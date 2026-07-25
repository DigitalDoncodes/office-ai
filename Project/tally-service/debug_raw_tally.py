import asyncio
import httpx

async def test_raw_tally():
    client_url = "http://localhost:9001"
    
    company_xml = """<ENVELOPE>
    <HEADER>
        <VERSION>1</VERSION>
        <TALLYREQUEST>Export</TALLYREQUEST>
        <TYPE>Data</TYPE>
        <ID>Companies</ID>
    </HEADER>
    <BODY>
        <DESC>
            <STATICVARIABLES>
                <SVEXPORTFORMAT>$$SysName:XML</SVEXPORTFORMAT>
            </STATICVARIABLES>
            <TDL>
                <TDLMESSAGE>
                    <COLLECTION NAME="CompanyList" ISMODIFY="No" IS 중에="No">
                        <TYPE>Company</TYPE>
                        <FETCH>Name, BooksFrom, State</FETCH>
                    </COLLECTION>
                </TDLMESSAGE>
            </TDL>
        </DESC>
    </BODY>
</ENVELOPE>"""

    print("--- Testing Company Collection Request ---")
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(client_url, content=company_xml, headers={"Content-Type": "text/xml"})
            print(f"Status Code: {response.status_code}")
            # Safely handle raw bytes and decode with fallback encodings
            raw_text = response.content.decode("utf-16", errors="ignore") if b"\x00" in response.content[:100] else response.text
            print(raw_text[:500]) # Print first 500 chars safely
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_raw_tally())