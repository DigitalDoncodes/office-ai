import asyncio
from app.services.tally_client import TallyClient
from app.services.xml_parser import TallyXMLBuilder, TallyXMLParser

async def test_daybook_connection():
    print("Building DayBook request XML...")
    xml_req = TallyXMLBuilder.get_daybook_xml(from_date="20260401", to_date="20260725")
    
    print("Sending DayBook request to Tally connector...")
    try:
        raw_xml_resp = await TallyClient.send_xml_request(xml_req)
        print("Successfully received DayBook XML response from Tally!")
        
        # Save raw response for inspection
        with open("debug_daybook.xml", "w", encoding="utf-8") as f:
            f.write(raw_xml_resp)
        print("Raw XML saved to debug_daybook.xml for inspection.")
        
        parsed_data = TallyXMLParser.parse_response(raw_xml_resp)
        print("Successfully parsed DayBook XML!")
        
    except Exception as e:
        print(f"ERROR: {e}")
        # Print lines around line 146 if file was written
        try:
            with open("debug_daybook.xml", "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
                print("\n--- Inspecting around line 146 ---")
                start = max(0, 140 - 1)
                end = min(len(lines), 155)
                for idx in range(start, end):
                    print(f"{idx + 1}: {lines[idx].strip()}")
        except Exception as inner_e:
            print(f"Could not read debug file: {inner_e}")

if __name__ == "__main__":
    asyncio.run(test_daybook_connection())