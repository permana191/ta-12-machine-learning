import os
import json
import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder='templates', static_folder='static')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model', 'xgboost_tsunami_model.pkl')
METRICS_PATH = os.path.join(BASE_DIR, 'model', 'metrics.json')
DATA_PATH = os.path.join(BASE_DIR, 'data', 'earthquake_data_tsunami.csv')

artifact = joblib.load(MODEL_PATH)
model = artifact['model']
feature_cols = artifact['feature_cols']
alert_map = artifact['alert_map']

with open(METRICS_PATH, 'r') as f:
    metrics = json.load(f)

@app.route('/')
def index():
    return render_template('index.html', metrics=metrics)

@app.route('/api/metrics')
def api_metrics():
    return jsonify(metrics)

@app.route('/api/dataset-sample')
def dataset_sample():
    df = pd.read_csv(DATA_PATH).head(25)
    return jsonify(df.to_dict(orient='records'))

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json() or {}
        alert_str = str(data.get('alert', 'yellow')).lower()
        alert_enc = alert_map.get(alert_str, 1)

        row = {
            'magnitude': float(data.get('magnitude', 7.2)),
            'depth': float(data.get('depth', 28.0)),
            'sig': float(data.get('sig', 1100)),
            'mmi': float(data.get('mmi', 7)),
            'cdi': float(data.get('cdi', 6)),
            'nst': float(data.get('nst', 320)),
            'dmin': float(data.get('dmin', 1.2)),
            'gap': float(data.get('gap', 25.0)),
            'latitude': float(data.get('latitude', -6.5)),
            'longitude': float(data.get('longitude', 105.0)),
            'alert_encoded': alert_enc,
            'Year': int(data.get('Year', 2026)),
            'Month': int(data.get('Month', 12))
        }
        X_input = pd.DataFrame([row])[feature_cols]
        prob = float(model.predict_proba(X_input)[0][1])
        pred = int(prob >= 0.5)

        if prob >= 0.75:
            risk_level = "RISIKO TINGGI"
            advice = "Potensi tsunami sangat kuat. Segera aktifkan sistem peringatan dini dan evakuasi wilayah pesisir."
            badge = "danger"
        elif prob >= 0.45:
            risk_level = "WASPADA"
            advice = "Parameter seismik menunjukkan peluang tsunami moderat. Lakukan pemantauan muka air laut & buoy secara intensif."
            badge = "warning"
        else:
            risk_level = "AMAN / RENDAH"
            advice = "Potensi pembangkitan gelombang tsunami tergolong rendah berdasarkan kedalaman dan magnitudo saat ini."
            badge = "safe"

        return jsonify({
            'prediction': pred,
            'label': 'BERPOTENSI TSUNAMI' if pred == 1 else 'NON-TSUNAMI',
            'probability': round(prob * 100, 2),
            'risk_level': risk_level,
            'advice': advice,
            'badge': badge,
            'input': row
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
