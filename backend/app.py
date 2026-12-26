from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from pathlib import Path
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

MODELS = Path(__file__).resolve().parent / "models"
energy_model = joblib.load(MODELS / "energy_model.pkl")
bill_model = joblib.load(MODELS / "bill_model.pkl")

# DB INIT
def init_db():
    conn = sqlite3.connect("energy.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            appliances REAL,
            usage REAL,
            occupancy REAL,
            energy REAL,
            bill REAL
        )
    """)

    conn.commit()
    conn.close()

init_db()

# 🔥 PREDICT
@app.route('/predict_energy', methods=['POST'])
def predict_energy():
    data = request.json

    temp = float(data['temperature'])
    usage = float(data['usage_hours'])
    occupancy = float(data['occupancy'])

    lights = float(data['lights'])
    fans = float(data['fans'])
    ac = float(data['ac'])
    tv = float(data['tv'])
    fridge = float(data['fridge'])

    appliances = lights + fans + ac + tv + fridge

    X = pd.DataFrame([{"temperature": temp, "num_occupants": occupancy,
                       "appliance_usage_hours": usage}])
    energy = float(energy_model.predict(X)[0])
    bill = float(bill_model.predict(pd.DataFrame([{"energy_consumption": energy}]))[0])

    conn = sqlite3.connect("energy.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO history (temperature, appliances, usage, occupancy, energy, bill)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (temp, appliances, usage, occupancy, energy, bill))

    conn.commit()
    conn.close()

    return jsonify({
        "prediction": round(energy,2),
        "bill": round(bill,2)
    })

# 📊 HISTORY
@app.route('/history', methods=['GET'])
def history():
    conn = sqlite3.connect("energy.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM history")
    rows = cursor.fetchall()
    conn.close()
    return jsonify({"history": rows})

# Rule-based tips (not ML)
@app.route('/tips', methods=['POST'])
def tips():
    data = request.json
    result = []
    if float(data['energy']) > 10.34:  # top 25% of the dataset
        result.append("High energy usage detected")
    else:
        result.append("Energy usage is in the normal range")
    if float(data['usage_hours']) > 8:
        result.append("Try reducing appliance usage hours")
    return jsonify({"tips": result})

# RUN
if __name__ == '__main__':
    app.run(debug=True)