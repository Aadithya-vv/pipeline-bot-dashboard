# detection.py

import cv2
import time
from sensors import get_sensor

last_detection_time = 0
THRESHOLD = 2000   # adjust based on sensor

def detect_leak_or_crack(frame):
    global last_detection_time

    sensor = get_sensor()
    moisture = sensor.get("moisture", 0)

    current_time = time.time()

    # 🚨 ONLY moisture detection (stable)
    if moisture > THRESHOLD and current_time - last_detection_time > 5:
        last_detection_time = current_time

        filename = f"static/detections/leak_{int(current_time)}.jpg"
        cv2.imwrite(filename, frame)

        return True, filename, "LEAK"

    return False, None, None