from fastapi import APIRouter
from sqlalchemy import text

from database import SessionLocal

router = APIRouter()


@router.get("/stores/{store_id}/metrics")
def metrics(store_id: str):

    db = SessionLocal()

    visitors = db.execute(text("""
        SELECT COUNT(DISTINCT visitor_id)
        FROM events
        WHERE store_id = :store_id
    """), {"store_id": store_id}).scalar()

    entries = db.execute(text("""
        SELECT COUNT(*)
        FROM events
        WHERE event_type='ENTRY'
        AND store_id=:store_id
    """), {"store_id": store_id}).scalar()

    purchases = db.execute(text("""
        SELECT COUNT(*)
        FROM events
        WHERE event_type='PURCHASE'
        AND store_id=:store_id
    """), {"store_id": store_id}).scalar()

    conversion = 0

    if entries:
        conversion = round(
            purchases * 100 / entries,
            2
        )

    return {
        "unique_visitors": visitors,
        "conversion_rate": conversion
    }