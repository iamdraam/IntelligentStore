# import cv2
# import os
# import traceback
# from detector import PersonDetector
# from tracker import PersonTracker
# from event_generator import create_entry_event
# from publisher import publish

# VIDEO_PATH = "../data/videos/store1/cam1_zone.mp4"
# STORE_ID = "STORE_001"
# CAMERA_ID = "CAM_3"

# def main():
#     try:
#         print("\n========== DEBUG START ==========")
#         print("Current Directory :", os.getcwd())
#         print("Video Path        :", VIDEO_PATH)
#         print("File Exists       :", os.path.exists(VIDEO_PATH))
#         print("\nCreating Detector...")
#         detector = PersonDetector()
#         print("Detector Created Successfully")
#         print("\nCreating Tracker...")
#         tracker = PersonTracker()
#         print("Tracker Created Successfully")
#         print("\nOpening Video...")
#         cap = cv2.VideoCapture(VIDEO_PATH)
#         seen_tracks = set()
#         print("Video Opened :", cap.isOpened())
#         if not cap.isOpened():
#             print("\nERROR: Cannot open video file")
#             return
#         seen_tracks = set()
#         frame_count = 0
#         print("\nStarting Frame Processing...\n")
#         while True:
#             ret, frame = cap.read()
#             if not ret:
#                 print("\nEnd of Video Reached")
#                 break
#             frame_count += 1
#             # Process only first 300 frames for testing
#             if frame_count > 300:
#                 print("Stopping after 300 frames")
#                 break
#             if frame_count % 30 == 0:
#                 print(f"Processing Frame : {frame_count}")
#             try:
#                 results = detector.detect(frame)
#                 tracks = tracker.update(results)
#                 print("Tracker IDs:", tracks.tracker_id)
#                 print("Number of detections:", len(tracks))
#                 print("Tracks object:", type(tracks))
#                 if hasattr(tracks, "tracker_id"):
#                     if tracks.tracker_id is not None:
#                         for track_id in tracks.tracker_id:
#                             if track_id is None:
#                                 continue
#                             if track_id not in seen_tracks:
#                                 seen_tracks.add(track_id)
#                                 print(
#                                     f"\nNew Visitor Detected: VIS_{track_id}"
#                                 )
#                                 print("Publishing event...")
#                                 event = create_entry_event(
#                                     STORE_ID,
#                                     CAMERA_ID,
#                                     f"VIS_{track_id}"
#                                 )
#                                 print("Publishing Event...")
#                                 publish(event)
#                                 print(
#                                     f"ENTRY EVENT -> VIS_{track_id}"
#                                 )
#             except Exception as frame_error:
#                 print(
#                     "\nFrame Processing Error:"
#                 )
#                 traceback.print_exc()
#             cv2.imshow(
#                 "Store Entry Detection",
#                 frame
#             )
#             if cv2.waitKey(1) & 0xFF == ord("q"):
#                 print("\nUser Quit")
#                 break
#         cap.release()
#         cv2.destroyAllWindows()
#         print("\n========== DEBUG END ==========")
#     except Exception as e:
#         print("\nFATAL ERROR OCCURRED\n")
#         traceback.print_exc()

# if __name__ == "__main__":
#     main()


import cv2
import traceback
from detector import PersonDetector
from tracker import PersonTracker
from event_generator import create_entry_event
from publisher import publish

VIDEO_PATH = "../data/videos/store1/cam1_zone.mp4"
STORE_ID = "STORE_001"
CAMERA_ID = "CAM_3"

def main():
    try:
        detector = PersonDetector()
        tracker = PersonTracker()

        cap = cv2.VideoCapture(VIDEO_PATH)
        seen_tracks = set()

        if not cap.isOpened():
            return

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            try:
                results = detector.detect(frame)
                tracks = tracker.update(results)

                if hasattr(tracks, "tracker_id"):
                    if tracks.tracker_id is not None:
                        for track_id in tracks.tracker_id:
                            if track_id is None:
                                continue

                            if track_id not in seen_tracks:
                                seen_tracks.add(track_id)

                                event = create_entry_event(
                                    STORE_ID,
                                    CAMERA_ID,
                                    f"VIS_{track_id}"
                                )

                                publish(event)

            except Exception:
                traceback.print_exc()

            cv2.imshow(
                "Store Entry Detection",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()

    except Exception:
        traceback.print_exc()

if __name__ == "__main__":
    main()