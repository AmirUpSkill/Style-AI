from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings 

# --- Create the engine --- 
engine = create_engine(settings.DATABASE_URL , pool_pre_ping=True)
# --- Create a SessionMaker --- 
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

