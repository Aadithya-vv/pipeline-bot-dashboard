# video_routes.py

from flask import Blueprint, Response
import cv2
from camera import get_processed_frame

video_bp = Blueprint('video', __name__)

def generate_frames():
    while True:
        frame = get_processed_frame()
        if frame is None:
            continue

        _, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@video_bp.route('/video')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')