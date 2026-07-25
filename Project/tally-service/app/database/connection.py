from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Note: Ensure special characters in your password are URL-encoded (e.g., '@' becomes '%40')
DATABASE_URL = "postgresql+psycopg://postgres:Aaruraan%4073@localhost:5432/office_ai_db"

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()