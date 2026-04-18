import cv2
import time
from sensors import get_sensor

last_detection_time = 0
frame_streak = 0

THRESHOLD = 2000
REQUIRED_FRAMES = 4


def detect_leak_or_crack(frame):
    global last_detection_time, frame_streak

    current_time = time.time()

    # =========================
    # 🔹 MOISTURE
    # =========================
    sensor = get_sensor()
    moisture = sensor.get("moisture", 0)

    if moisture > THRESHOLD and current_time - last_detection_time > 5:
        last_detection_time = current_time
        filename = f"static/detections/leak_{int(current_time)}.jpg"
        cv2.imwrite(filename, frame)
        return True, filename, "LEAK"

    # =========================
    # 🔹 PIPE DETECTION (KEY PART)
    # =========================
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    edges = cv2.Canny(blur, 50, 150)

    # detect pipe lines (horizontal)
    lines = cv2.HoughLinesP(
        edges,
        1,
        3.14 / 180,
        threshold=80,
        minLineLength=120,
        maxLineGap=20
    )

    pipe_roi = None

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]

            # keep only horizontal lines
            if abs(y2 - y1) < 20:
                # draw pipe line
                cv2.line(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

                # define ROI around pipe
                y_top = max(0, y1 - 40)
                y_bottom = min(frame.shape[0], y1 + 40)

                pipe_roi = frame[y_top:y_bottom, :]

                break

    if pipe_roi is None:
        return False, None, None

    # =========================
    # 🔹 DEFECT DETECTION ONLY INSIDE PIPE
    # =========================
    roi_gray = cv2.cvtColor(pipe_roi, cv2.COLOR_BGR2GRAY)
    roi_blur = cv2.GaussianBlur(roi_gray, (5, 5), 0)

    found_defect = False

    # --- holes ---
    _, thresh = cv2.threshold(roi_blur, 60, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        area = cv2.contourArea(cnt)

        if 800 < area < 6000:
            x, y, w, h = cv2.boundingRect(cnt)

            aspect_ratio = w / float(h + 1)

            if 0.6 < aspect_ratio < 1.4:
                found_defect = True
                cv2.rectangle(pipe_roi, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # --- cracks ---
    roi_edges = cv2.Canny(roi_blur, 50, 150)

    crack_lines = cv2.HoughLinesP(
        roi_edges,
        1,
        3.14 / 180,
        threshold=60,
        minLineLength=60,
        maxLineGap=10
    )

    if crack_lines is not None:
        for line in crack_lines:
            x1, y1, x2, y2 = line[0]

            length = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5

            if length > 50:
                found_defect = True
                cv2.line(pipe_roi, (x1, y1), (x2, y2), (0, 0, 255), 2)

    # =========================
    # 🔥 STABILITY FILTER
    # =========================
    if found_defect:
        frame_streak += 1
    else:
        frame_streak = 0

    if frame_streak >= REQUIRED_FRAMES and current_time - last_detection_time > 5:
        last_detection_time = current_time
        frame_streak = 0

        filename = f"static/detections/defect_{int(current_time)}.jpg"
        cv2.imwrite(filename, frame)

        return True, filename, "DEFECT"

    return False, None, None