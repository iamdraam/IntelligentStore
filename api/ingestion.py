from fastapi import APIRouter
from sqlalchemy import text
from database import SessionLocal
import json

router = APIRouter()

@router.post("/events/ingest")

def ingest(event: dict):
    db = SessionLocal()
    try:
        event["metadata"] = json.dumps(
            event.get("metadata", {})
        )
        query = text("""
        INSERT INTO events
        (
            event_id,
            store_id,
            camera_id,
            visitor_id,
            event_type,
            timestamp,
            zone_id,
            dwell_ms,
            is_staff,
            confidence,
            metadata
        )
        VALUES
        (
            :event_id,
            :store_id,
            :camera_id,
            :visitor_id,
            :event_type,
            :timestamp,
            :zone_id,
            :dwell_ms,
            :is_staff,
            :confidence,
            CAST(:metadata AS JSONB)
        )
        """)
        db.execute(query, event)
        db.commit()
        return {"status": "inserted"}
    except Exception as e:
        db.rollback()
        return {
            "status": "failed",
            "error": str(e)
        }
    finally:
        db.close()