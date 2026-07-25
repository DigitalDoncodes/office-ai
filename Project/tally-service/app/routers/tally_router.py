from fastapi import APIRouter, HTTPException, Query
from app.services.tally_sdk.company import CompanyService
from app.services.tally_sdk.ledgers import LedgerService
from app.services.tally_sdk.groups import GroupService
from app.services.tally_sdk.stock import StockService
from app.services.tally_sdk.vouchers import VoucherService
from app.services.tally_sdk.exceptions import TallySDKError

router = APIRouter(prefix="/api/v1/tally", tags=["Tally SDK Gateway"])

@router.get("/company")
async def get_company():
    try:
        service = CompanyService()
        data = await service.get_company()
        return {"status": "success", "data": data}
    except TallySDKError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/ledgers")
async def get_ledgers():
    try:
        service = LedgerService()
        data = await service.get_ledgers()
        return {"status": "success", "total": len(data), "data": data}
    except TallySDKError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/groups")
async def get_groups():
    try:
        service = GroupService()
        data = await service.get_groups()
        return {"status": "success", "total": len(data), "data": data}
    except TallySDKError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/stock")
async def get_stock():
    try:
        service = StockService()
        data = await service.get_stock()
        return {"status": "success", "total": len(data), "data": data}
    except TallySDKError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/vouchers")
async def get_vouchers(
    from_date: str = Query(default="20260401", description="Start date YYYYMMDD"),
    to_date: str = Query(default="20260725", description="End date YYYYMMDD")
):
    try:
        service = VoucherService()
        data = await service.get_vouchers(from_date=from_date, to_date=to_date)
        return {"status": "success", "from_date": from_date, "to_date": to_date, "total": len(data), "data": data}
    except TallySDKError as e:
        raise HTTPException(status_code=502, detail=str(e))