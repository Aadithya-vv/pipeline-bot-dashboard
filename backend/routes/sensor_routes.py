from flask import Blueprint, request, jsonify
from sensors import update_sensor, get_sensor

sensor_bp = Blueprint('sensor', __name__)

@sensor_bp.route('/sensor', methods=['POST'])
def update():
    data = request.json
    update_sensor(data)
    return {"status": "ok"}

@sensor_bp.route('/sensor', methods=['GET'])
def read():
    return jsonify(get_sensor())