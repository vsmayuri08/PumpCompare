from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

FUEL_PRICES = {
    "chennai":   {"name": "Chennai",   "petrol": 102.63, "diesel": 88.95, "cng": 82.00},
    "mumbai":    {"name": "Mumbai",    "petrol": 104.21, "diesel": 89.97, "cng": 75.50},
    "delhi":     {"name": "Delhi",     "petrol": 94.72,  "diesel": 87.62, "cng": 74.09},
    "bangalore": {"name": "Bengaluru", "petrol": 102.86, "diesel": 88.94, "cng": 79.00},
    "hyderabad": {"name": "Hyderabad", "petrol": 107.41, "diesel": 95.65, "cng": 84.00},
    "kolkata":   {"name": "Kolkata",   "petrol": 104.95, "diesel": 91.76, "cng": 63.00},
    "pune":      {"name": "Pune",      "petrol": 104.52, "diesel": 90.82, "cng": 76.00},
    "ahmedabad": {"name": "Ahmedabad", "petrol": 96.63,  "diesel": 92.38, "cng": 61.50},
    "jaipur":    {"name": "Jaipur",    "petrol": 104.88, "diesel": 90.36, "cng": 71.00},
    "lucknow":   {"name": "Lucknow",   "petrol": 94.65,  "diesel": 87.85, "cng": 83.00},
    "bhopal":    {"name": "Bhopal",    "petrol": 108.65, "diesel": 93.52, "cng": 79.00},
}

@app.route("/")
def index():
    cities = {key: val["name"] for key, val in FUEL_PRICES.items()}
    return render_template("index.html", cities=cities, all_prices=FUEL_PRICES)

@app.route("/api/prices")
def get_prices():
    city1 = request.args.get("city1", "")
    city2 = request.args.get("city2", "")
    if city1 not in FUEL_PRICES or city2 not in FUEL_PRICES:
        return jsonify({"error": "Invalid city"}), 400
    data1 = FUEL_PRICES[city1]
    data2 = FUEL_PRICES[city2]
    result = {
        "city1": data1,
        "city2": data2,
        "comparison": {
            "petrol_diff": round(abs(data1["petrol"] - data2["petrol"]), 2),
            "diesel_diff": round(abs(data1["diesel"] - data2["diesel"]), 2),
            "cng_diff":    round(abs(data1["cng"]    - data2["cng"]),    2),
            "petrol_cheaper": "city1" if data1["petrol"] < data2["petrol"] else "city2" if data2["petrol"] < data1["petrol"] else "same",
            "diesel_cheaper": "city1" if data1["diesel"] < data2["diesel"] else "city2" if data2["diesel"] < data1["diesel"] else "same",
            "cng_cheaper":    "city1" if data1["cng"]    < data2["cng"]    else "city2" if data2["cng"]    < data1["cng"]    else "same",
        }
    }
    return jsonify(result)

@app.route("/api/all-prices")
def all_prices():
    return jsonify(FUEL_PRICES)

if __name__ == "__main__":
    app.run(debug=True)
