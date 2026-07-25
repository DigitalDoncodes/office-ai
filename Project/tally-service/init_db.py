from app.database.connection import engine, Base
from app.database.models import SyncAuditLog, CompanyMaster, LedgerMaster

def init_database():
    print("Initializing PostgreSQL database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_database()