# =============================================================================
# main.py - FastAPI application and its endpoints.
# =============================================================================

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db import get_db

# The app object uvicorn serves; title/version show up in the docs.
app = FastAPI(title="TCG Platform API", version="0.1.0")

@app.get("/health")
def health():
    # Liveness check: proves the server runs
    return {"status": "ok"}

@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    # Readiness check: proves we can query postgres and our extensions loaded.
    extensions = db.execute(
        text("SELECT extname FROM pg_extension ORDER BY extname")
    ).scalars().all()
    return {"database": "ok", "extensions": extensions}

@app.get("/games")
def list_games(db: Session = Depends(get_db)):
    # First real data endpoint: returns the games seeded by the schema
    rows = db.execute(text("SELECT id, code, name FROM games ORDER BY id")).mappings().all()
    #.mappings() gives dict-like rows; convert so FastAPI returns JSON 
    return [dict(row) for row in rows]