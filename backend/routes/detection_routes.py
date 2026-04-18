# detection_routes.py

from flask import Blueprint, jsonify
import os
from camera import get_detection_status

detect_bp = Blueprint('detect', __name__)

@detect_bp.route('/detections')
def detections():
    path = 'static/detections'

    if not os.path.exists(path):
        os.makedirs(path)

    files = os.listdir(path)
    return jsonify(files)

@detect_bp.route('/status')
def status():
    return jsonify(get_detection_status())