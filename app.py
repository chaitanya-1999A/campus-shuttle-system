from flask import Flask, jsonify

app = Flask(__name__)

# Fake shuttle data for now
shuttles = {
    "shuttle-1": {
        "name": "Campus Loop A",
        "current_location": {"lat": 37.123, "lng": -121.456},
        "status": "ON_TIME",
    },
    "shuttle-2": {
        "name": "Campus Loop B",
        "current_location": {"lat": 37.200, "lng": -121.500},
        "status": "DELAYED",
    },
}

# Sample shuttle stops
stops = {
    "stop-1": {"name": "Main Gate", "lat": 37.100, "lng": -121.400},
    "stop-2": {"name": "Library", "lat": 37.110, "lng": -121.410},
    "stop-3": {"name": "Student Center", "lat": 37.120, "lng": -121.420},
}

# Sample shuttle routes
routes = {
    "route-1": {
        "name": "North Campus Loop",
        "stops": ["stop-1", "stop-2", "stop-3"]
    },
    "route-2": {
        "name": "South Campus Loop",
        "stops": ["stop-3", "stop-2", "stop-1"]
    }
}
import math

def calculate_distance(lat1, lng1, lat2, lng2):
    # simple Euclidean distance in this small-map simulation
    return math.sqrt((lat1 - lat2)**2 + (lng1 - lng2)**2)

@app.route("/")
def home():
    return "Campus Shuttle System Running!"


@app.route("/api/location/<shuttle_id>", methods=["GET"])
def get_shuttle_location(shuttle_id):
    shuttle = shuttles.get(shuttle_id)

    if shuttle is None:
        return jsonify({"error": "Shuttle not found"}), 404

    return jsonify(
        {
            "id": shuttle_id,
            "name": shuttle["name"],
            "current_location": shuttle["current_location"],
            "status": shuttle["status"],
        }
    )


@app.route("/api/shuttles", methods=["GET"])
def list_shuttles():
    result = []
    for shuttle_id, shuttle_data in shuttles.items():
        result.append(
            {
                "id": shuttle_id,
                "name": shuttle_data["name"],
                "current_location": shuttle_data["current_location"],
                "status": shuttle_data["status"],
            }
        )

    return jsonify({"shuttles": result})


@app.route("/api/stops", methods=["GET"])
def list_stops():
    result = []
    for stop_id, stop_data in stops.items():
        result.append(
            {
                "id": stop_id,
                "name": stop_data["name"],
                "lat": stop_data["lat"],
                "lng": stop_data["lng"],
            }
        )
    return jsonify({"stops": result})

@app.route("/api/routes", methods=["GET"])
def list_routes():
    result = []
    for route_id, route_data in routes.items():
        result.append({
            "id": route_id,
            "name": route_data["name"],
            "stops": route_data["stops"]
        })
    return jsonify({"routes": result})
@app.route("/api/arrival-time/<shuttle_id>/<stop_id>", methods=["GET"])
def get_arrival_time(shuttle_id, stop_id):
    shuttle = shuttles.get(shuttle_id)
    stop = stops.get(stop_id)

    if shuttle is None:
        return jsonify({"error": "Shuttle not found"}), 404
    if stop is None:
        return jsonify({"error": "Stop not found"}), 404

    shuttle_lat = shuttle["current_location"]["lat"]
    shuttle_lng = shuttle["current_location"]["lng"]

    stop_lat = stop["lat"]
    stop_lng = stop["lng"]

    # distance between shuttle and stop
    dist = calculate_distance(shuttle_lat, shuttle_lng, stop_lat, stop_lng)

    # assume shuttle speed ~0.003 degrees per minute (fake but realistic)
    eta_minutes = max(1, round(dist / 0.003))

    return jsonify({
        "shuttle_id": shuttle_id,
        "stop_id": stop_id,
        "eta_minutes": eta_minutes
    })

# This part actually starts the server
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)