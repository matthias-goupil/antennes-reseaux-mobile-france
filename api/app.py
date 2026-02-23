import numpy as np
from flask import Flask, jsonify, make_response, request
import pandas as pd


app = Flask(__name__)

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = 'http://localhost:3000'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    response.headers['Access-Control-Allow-Methods'] = 'GET,POST,OPTIONS'
    return response

@app.route('/', methods=['GET', 'OPTIONS'])
def get_antennes():
    if request.method == 'OPTIONS':
        return make_response('', 204)

    # lire le CSV
    df = pd.read_csv('data.csv', sep=';')
    df = df.replace({np.nan: None})

    # convertir latitude et longitude en float
    for col in ['latitude', 'longitude']:
        if col in df.columns:
            df[col] = df[col].apply(lambda x: float(str(x).replace(',', '.')) if x is not None else None)

    # récupérer les paramètres de la bounding box depuis la requête
    try:
        lat_min = float(request.args.get('lat_min', -90))
        lat_max = float(request.args.get('lat_max', 90))
        lon_min = float(request.args.get('lon_min', -180))
        lon_max = float(request.args.get('lon_max', 180))
    except ValueError:
        return jsonify({"error": "Invalid bounding box parameters"}), 400

    # filtrer le dataframe
    df_filtered = df[
        (df['latitude'] >= lat_min) &
        (df['latitude'] <= lat_max) &
        (df['longitude'] >= lon_min) &
        (df['longitude'] <= lon_max)
        ]

    # convertir en dict pour JSON
    data = df_filtered.to_dict(orient='records')

    return jsonify(data)