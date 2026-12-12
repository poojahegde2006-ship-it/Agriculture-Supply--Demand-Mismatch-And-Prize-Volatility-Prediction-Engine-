from flask import Flask, jsonify, request
from flask import send_from_directory
from flask_cors import CORS

app = Flask(
    __name__,
    static_folder=".",
    static_url_path=""
)
CORS(app)


# HOME PAGE
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# TEST BACKEND CONNECTION
@app.route("/api/status")
def status():
    return jsonify({
        "status": "success",
        "message": "AgriPredict backend is running!"
    })


# CROP PRICE INFORMATION
@app.route("/api/crop")
def crop_info():

    crop = request.args.get("crop", "tomato").lower()
    market = request.args.get("market", "Hubballi")

    prices = {
        "tomato": 2200,
        "onion": 1800,
        "potato": 1600
    }

    if crop not in prices:
        return jsonify({
            "error": "Crop not found"
        }), 404

    return jsonify({
        "crop": crop.title(),
        "market": market,
        "price_per_quintal": prices[crop],
        "data_type": "Demo data"
    })


# ROUTE PLANNING
@app.route("/api/route", methods=["POST"])
def route_plan():

    data = request.get_json(silent=True) or {}

    source = data.get("source")
    destination = data.get("destination")

    if not source or not destination:
        return jsonify({
            "error": "Enter starting point and destination"
        }), 400

    return jsonify({
        "source": source,
        "destination": destination,
        "distance_km": 100,
        "estimated_time": "2 hours",
        "data_type": "Demo data"
    })


# MARKET RECOMMENDATION
@app.route("/api/recommendation")
def recommendation():

    return jsonify({
        "message": "Compare market prices, transport "
                   "costs and crop conditions before selling.",
        "data_type": "Demo recommendation"
    })


# START PYTHON SERVER
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )