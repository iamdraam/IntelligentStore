# import requests
# from uuid import uuid4

# API_URL = "http://127.0.0.1:8000/events/ingest"


# def publish(event):

#     try:

#         response = requests.post(
#             API_URL,
#             json=event,
#             timeout=10
#         )

#         print("\n===== API RESPONSE =====")
#         print("Status Code:", response.status_code)
#         print("Response:", response.text)
#         print("========================\n")

#         if response.status_code in [200, 201]:

#             print(
#                 f"[SUCCESS] Event Published: "
#                 f"{event['event_type']} | "
#                 f"{event['visitor_id']}"
#             )

#             return True

#         else:

#             print(
#                 f"[ERROR] API returned "
#                 f"{response.status_code}"
#             )

#             return False

#     except Exception as e:

#         print(
#             f"[ERROR] Failed to publish event: {e}"
#         )

#         return False


# if __name__ == "__main__":

#     sample_event = {
#         "event_id": str(uuid4()),
#         "store_id": "STORE_001",
#         "camera_id": "CAM_3",
#         "visitor_id": "VIS_101",
#         "event_type": "ENTRY",
#         "timestamp": "2026-06-03T10:00:00",
#         "zone_id": "ENTRY_ZONE",
#         "dwell_ms": 0,
#         "is_staff": False,
#         "confidence": 0.98,
#         "metadata": {}
#     }

#     print("Sending Event:")
#     print(sample_event)

#     publish(sample_event)

import requests
from uuid import uuid4

API_URL = "http://127.0.0.1:8000/events/ingest"


def publish(event):

    try:

        response = requests.post(
            API_URL,
            json=event,
            timeout=10
        )

        if response.status_code in [200, 201]:

            return True

        else:

            return False

    except Exception:

        return False


if __name__ == "__main__":

    sample_event = {
        "event_id": str(uuid4()),
        "store_id": "STORE_001",
        "camera_id": "CAM_3",
        "visitor_id": "VIS_101",
        "event_type": "ENTRY",
        "timestamp": "2026-06-03T10:00:00",
        "zone_id": "ENTRY_ZONE",
        "dwell_ms": 0,
        "is_staff": False,
        "confidence": 0.98,
        "metadata": {}
    }

    publish(sample_event)