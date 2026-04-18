DEMO_MODE = True

sensor_data = {
    "moisture": 0
}


def update_sensor(data):
    global sensor_data
    sensor_data.update(data)


def get_sensor():
    if DEMO_MODE:
        return {"moisture": 0}  # set 3000 to simulate leak

    return sensor_data