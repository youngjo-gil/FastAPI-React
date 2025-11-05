from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import text
from app.core.db import engine, Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    # ── startup ─────────────────────────────────────────────
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))     # 연결 확인
    Base.metadata.create_all(bind=engine)  # 테이블 생성(필요 시)
    yield
    # ── shutdown ────────────────────────────────────────────
    engine.dispose()

app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {"ok": True}
