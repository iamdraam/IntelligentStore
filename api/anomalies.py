from fastapi import APIRouter

router = APIRouter()

@router.get("/stores/{store_id}/anomalies")
def anomalies(store_id: str):

    return [
        {
            "severity": "WARN",
            "type": "QUEUE_SPIKE",
            "suggested_action":
                "Open additional billing counter"
        }
    ]