from fastapi import APIRouter

from app.db.mongo import db

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    mongo_ok = False
    if db is not None:
        try:
            await db.command("ping")
            mongo_ok = True
        except Exception:
            mongo_ok = False

    return {
        "status": "ok",
        "mongo_connected": mongo_ok,
    }

