import asyncio
from app.services.tally_sdk.company import CompanyService
from app.services.tally_sdk.ledgers import LedgerService

async def verify_sdk_domains():
    print("Testing CompanyService...")
    company_service = CompanyService()
    try:
        company_data = await company_service.get_company()
        print("Company Data Result:", company_data)
    except Exception as e:
        print("Company Error:", e)

    print("\nTesting LedgerService...")
    ledger_service = LedgerService()
    try:
        ledgers = await ledger_service.get_ledgers()
        print(f"Fetched {len(ledgers)} ledgers successfully. Sample:", ledgers[:3])
    except Exception as e:
        print("Ledgers Error:", e)

if __name__ == "__main__":
    asyncio.run(verify_sdk_domains())