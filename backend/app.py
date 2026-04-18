# app.py

from flask import Flask
from flask_cors import CORS

from routes.video_routes import video_bp
from routes.sensor_routes import sensor_bp
from routes.detection_routes import detect_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(video_bp)
app.register_blueprint(sensor_bp)
app.register_blueprint(detect_bp)

if __name__ == "__main__":
    app.run(debug=True)