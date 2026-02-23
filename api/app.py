from flask import Flask, jsonify, make_response, request
from models.antenne import db, Antenne

app = Flask(__name__)

# Configurer la base de données
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://root:root@postgres:5432/app'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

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

    # récupérer les paramètres de la bounding box depuis la requête
    try:
        lat_min = float(request.args.get('lat_min', -90))
        lat_max = float(request.args.get('lat_max', 90))
        lon_min = float(request.args.get('lon_min', -180))
        lon_max = float(request.args.get('lon_max', 180))
    except ValueError:
        return jsonify({"error": "Invalid bounding box parameters"}), 400

    # requête SQLAlchemy avec filtre bounding box
    antennes_query = Antenne.query.filter(
        Antenne.latitude >= lat_min,
        Antenne.latitude <= lat_max,
        Antenne.longitude >= lon_min,
        Antenne.longitude <= lon_max
    )

    # récupérer les résultats
    antennes = antennes_query.all()

    # convertir en dict pour JSON
    data = []
    for a in antennes:
        data.append({
            "id": a.id,
            "code_op": a.code_op,
            "date_ouverturecommerciale_5g": str(a.date_ouverturecommerciale_5g) if a.date_ouverturecommerciale_5g else None,
            "id_site_partage": a.id_site_partage,
            "id_station_anfr": a.id_station_anfr,
            "insee_com": a.insee_com,
            "insee_dep": a.insee_dep,
            "latitude": a.latitude,
            "longitude": a.longitude,
            "mes_4g_trim": a.mes_4g_trim,
            "nom_com": a.nom_com,
            "nom_dep": a.nom_dep,
            "nom_op": a.nom_op,
            "nom_reg": a.nom_reg,
            "num_site": a.num_site,
            "site_2g": a.site_2g,
            "site_3g": a.site_3g,
            "site_4g": a.site_4g,
            "site_5g": a.site_5g,
            "site_5g_1800_m_hz": a.site_5g_1800_m_hz,
            "site_5g_2100_m_hz": a.site_5g_2100_m_hz,
            "site_5g_3500_m_hz": a.site_5g_3500_m_hz,
            "site_5g_700_m_hz": a.site_5g_700_m_hz,
            "site_5g_800_m_hz": a.site_5g_800_m_hz,
            "site_DCC": a.site_DCC,
            "site_ZB": a.site_ZB,
            "site_capa_240mbps": a.site_capa_240mbps,
            "site_strategique": a.site_strategique,
            "x": a.x,
            "y": a.y
        })

    return jsonify(data)