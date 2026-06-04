from uuid import uuid4
from datetime import datetime


def base_event(
    store_id: str,
    camera_id: str,
    visitor_id: str,
    event_type: str,
    zone_id: str = None,
    dwell_ms: int = 0,
    confidence: float = 0.95,
    metadata: dict = None
):

    if metadata is None:
        metadata = {}

    return {
        "event_id": str(uuid4()),
        "store_id": store_id,
        "camera_id": camera_id,
        "visitor_id": visitor_id,
        "event_type": event_type,
        "timestamp": datetime.utcnow().isoformat(),
        "zone_id": zone_id,
        "dwell_ms": dwell_ms,
        "is_staff": False,
        "confidence": confidence,
        "metadata": metadata
    }


def create_entry_event(
    store_id: str,
    camera_id: str,
    visitor_id: str
):

    return base_event(
        store_id=store_id,
        camera_id=camera_id,
        visitor_id=visitor_id,
        event_type="ENTRY",
        zone_id="ENTRY_ZONE"
    )


def create_exit_event(
    store_id: str,
    camera_id: str,
    visitor_id: str
):

    return base_event(
        store_id=store_id,
        camera_id=camera_id,
        visitor_id=visitor_id,
        event_type="EXIT",
        zone_id="EXIT_ZONE"
    )


def create_zone_visit_event(
    store_id: str,
    camera_id: str,
    visitor_id: str,
    zone_id: str
):

    return base_event(
        store_id=store_id,
        camera_id=camera_id,
        visitor_id=visitor_id,
        event_type="ZONE_VISIT",
        zone_id=zone_id
    )


def create_dwell_event(
    store_id: str,
    camera_id: str,
    visitor_id: str,
    zone_id: str,
    dwell_ms: int
):

    return base_event(
        store_id=store_id,
        camera_id=camera_id,
        visitor_id=visitor_id,
        event_type="DWELL",
        zone_id=zone_id,
        dwell_ms=dwell_ms
    )


def create_billing_visit_event(
    store_id: str,
    camera_id: str,
    visitor_id: str
):

    return base_event(
        store_id=store_id,
        camera_id=camera_id,
        visitor_id=visitor_id,
        event_type="BILLING_VISIT",
        zone_id="BILLING_ZONE"
    )


def create_purchase_event(
    store_id: str,
    camera_id: str,
    visitor_id: str,
    basket_value: float
):

    return base_event(
        store_id=store_id,
        camera_id=camera_id,
        visitor_id=visitor_id,
        event_type="PURCHASE",
        zone_id="BILLING_ZONE",
        metadata={
            "basket_value": basket_value
        }
    )