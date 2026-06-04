from fastapi import APIRouter

router = APIRouter()

@router.get("/stores/{store_id}/funnel")
def funnel(store_id: str):

    return {
        "entry": 150,
        "zone_visit": 110,
        "billing": 70,
        "purchase": 40
    }