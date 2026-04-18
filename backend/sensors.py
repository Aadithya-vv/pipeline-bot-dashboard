# sensors.py

sensor_data = {
    "moisture": 0
}

def update_sensor(data):
    global sensor_data
    sensor_data.update(data)

def get_sensor():
    # 🔥 TEMP SIMULATION (remove when ESP32 connected)
    import random
    if random.randint(0, 25) == 1:
        sensor_data["moisture"] = 3000  # simulate leak
    else:
        sensor_data["moisture"] = 0

    return sensor_data