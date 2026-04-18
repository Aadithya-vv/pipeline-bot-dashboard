# camera.py

import cv2
from detection import detect_leak_or_crack

# 👉 Change index if needed (0/1/2)
camera = cv2.VideoCapture(1)

# Compact resolution
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

if not camera.isOpened():
    print("❌ Camera not detected")

latest_detection = {
    "status": "normal",
    "image": None
}

def get_processed_frame():
    global latest_detection

    success, frame = camera.read()

    if not success or frame is None:
        print("❌ Frame not captured")
        return None

    try:
        detected, filename, dtype = detect_leak_or_crack(frame)
    except Exception as e:
        print("❌ Detection error:", e)
        return frame  # still show camera even if detection fails

    if detected:
        latest_detection["status"] = "alert"
        latest_detection["image"] = filename

        cv2.putText(frame, "LEAK DETECTED!", (20,30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0,0,255), 2)
    else:
        latest_detection["status"] = "normal"

    return frame


def get_detection_status():
    return latest_detection