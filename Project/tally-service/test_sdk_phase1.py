import asyncio
from app.services.tally_sdk.company import CompanyService
from app.services.tally_sdk.ledgers import LedgerService

async def verify_sdk():
    print("Testing Tally SDK Company Service...")
    company_service = CompanyService()
    try:
        company = await company_service.get_company()
        print("Company Result:", company)
    except Exception as e:
        print("Company Fetch Error:", e)

    print("\nTesting Tally SDK Ledger Service...")
    ledger_service = LedgerService()
    try:
        ledgers = await ledger_service.get_ledgers()
        print(f"Successfully fetched {len(ledgers)} ledgers. Sample:", ledgers[:2])
    except Exception as e:
        print("Ledger Fetch Error:", e)

if __name__ == "__main__":
    asyncio.run(verify_sdk())