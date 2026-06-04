# import supervision as sv

# print("LOADED TRACKER.PY")

# class PersonTracker:
#     def __init__(self):
#         self.tracker = sv.ByteTrack()

#     def update(self, result):
#         print("TRACKER UPDATE CALLED")

#         detections = sv.Detections.from_ultralytics(result)

#         print("Detections:", type(detections))

#         tracked = self.tracker.update_with_detections(
#             detections
#         )

#         return tracked


import supervision as sv

class PersonTracker:
    def __init__(self):
        self.tracker = sv.ByteTrack()

    def update(self, result):
        detections = sv.Detections.from_ultralytics(result)

        tracked = self.tracker.update_with_detections(
            detections
        )

        return tracked