from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Numeric
from app.database.connection import Base

class SyncAuditLog(Base):
    __tablename__ = "sync_audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    sync_type = Column(String(50), nullable=False)  # e.g., COMPANY_SYNC, LEDGER_SYNC, VOUCHER_SYNC
    status = Column(String(20), nullable=False)      # SUCCESS / FAILED
    total_records = Column(Integer, default=0)
    details = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class CompanyMaster(Base):
    __tablename__ = "company_masters"

    id = Column(Integer, primary_key=True, index=True)
    guid = Column(String(100), unique=True, index=True)
    name = Column(String(255), nullable=False)
    books_from = Column(String(20), nullable=True)
    state = Column(String(100), nullable=True)
    synced_at = Column(DateTime, default=datetime.utcnow)

class LedgerMaster(Base):
    __tablename__ = "ledger_masters"

    id = Column(Integer, primary_key=True, index=True)  # <-- Fixed here
    guid = Column(String(100), unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    parent_group = Column(String(255), nullable=True)
    opening_balance = Column(Numeric(15, 2), default=0.00)
    closing_balance = Column(Numeric(15, 2), default=0.00)
    synced_at = Column(DateTime, default=datetime.utcnow)