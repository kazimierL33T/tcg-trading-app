# =============================================================================
# db.py - database connection setup.
# The engine manages a pool of connections; a session is one unit of work.
# =============================================================================

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

# One engine for the whole app; pool_are_ping drops connections that are no longer valid.
engine = create_engine(settings.database_url, pool_pre_ping=True)

# Factory that create new sessions to bound to our engine
SessionLocal = sessionmaker(binf=engine, autoflush=False)

def get_db():
    # FastApi dependency: opens a session per request
    db = SessionLocal()
    try:
        # hands it to the endpoint
        yield db
    finally:
        # and always closes it afterwards, even if the endpoint errored.
        db.close()