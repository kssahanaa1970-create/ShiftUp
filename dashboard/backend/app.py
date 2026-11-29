from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime
import random
import os

app = Flask(__name__)
CORS(app)

def get_traffic_data():
    vehicles = random.randint(800, 2000)
    speed = random.randint(15, 65)

    if vehicles > 1500 or speed < 25:
        congestion = "High"
    elif vehicles > 1100:
        congestion = "Medium"
    else:
        congestion = "Low"

    return {
        "vehicle_count": vehicles,
        "congestion": congestion,
        "average_speed": speed,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

@app.route("/")
def home():
    return jsonify({
        "project": "ShiftUp",
        "status": "Backend Running",
        "mode": "Live Demo Simulation"
    })

@app.route("/api/traffic")
def traffic():
    return jsonify(get_traffic_data())

@app.route("/api/incidents")
def incidents():
    data = get_traffic_data()

    if data["congestion"] == "High":
        alert = [{
            "id": 1,
            "type": "Heavy Traffic",
            "location": "Anna Salai",
            "severity": "High",
            "message": "Heavy traffic detected!"
        }]
    else:
        alert = [{
            "id": 1,
            "type": "Normal Traffic",
            "location": "Anna Salai",
            "severity": "Low",
            "message": "Traffic flowing normally."
        }]

    return jsonify(alert)

@app.route("/api/routes")
def routes():
    return jsonify([
        {
            "name": "Route A",
            "location": "Anna Salai",
            "status": "Congested",
            "travel_time": random.randint(25, 45)
        },
        {
            "name": "Route B",
            "location": "Mount Road",
            "status": "Clear",
            "travel_time": random.randint(10, 20)
        },
        {
            "name": "Route C",
            "location": "T Nagar",
            "status": "Moderate",
            "travel_time": random.randint(15, 30)
        }
    ])

@app.route("/api/dashboard")
def dashboard():
    return jsonify({
        "traffic": get_traffic_data(),
        "incidents": [{
            "type": "Traffic Monitoring",
            "location": "Chennai",
            "severity": "Live",
            "message": "Monitoring traffic conditions"
        }],
        "routes": [
            {"name": "Route A", "status": "Congested"},
            {"name": "Route B", "status": "Clear"},
            {"name": "Route C", "status": "Moderate"}
        ]
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )