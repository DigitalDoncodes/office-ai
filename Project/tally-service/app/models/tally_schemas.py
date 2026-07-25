from pydantic import BaseModel, Field
from typing import Optional, List, Any

class VoucherItem(BaseModel):
    date: Optional[str] = Field(default="", alias="DATE")
    voucher_type: Optional[str] = Field(default="", alias="VOUCHERTYPENAME")
    voucher_number: Optional[str] = Field(default="", alias="VOUCHERNUMBER")
    party_name: Optional[str] = Field(default="", alias="PARTYNAME")
    amount: Optional[str] = Field(default="", alias="AMOUNT")

    class Config:
        populate_by_name = True
        extra = "ignore"

class DayBookResponse(BaseModel):
    status: str
    from_date: str
    to_date: str
    total_vouchers: int
    vouchers: List[Any]