import pandas as pd
from datetime import datetime
from models.antenne import db, Antenne
from app import app

def parse_date(date_str):
    if pd.isna(date_str):
        return None
    try:
        return pd.to_datetime(date_str).date()
    except Exception:
        return None

def import_csv():
    with app.app_context():
        # Lire tout le CSV d'un coup avec pandas
        df = pd.read_csv('data.csv', sep=';', decimal=",")

        antennes = []
        for _, row in df.iterrows():
            antenne = Antenne(
                code_op=int(row["code_op"]),
                date_ouverturecommerciale_5g=parse_date(row.get("date_ouverturecommerciale_5g")),
                id_site_partage=row["id_site_partage"] if not pd.isna(row.get("id_site_partage")) else None,
                id_station_anfr=row["id_station_anfr"],
                insee_com=row["insee_com"],
                insee_dep=row["insee_dep"],
                latitude=float(row["latitude"]),
                longitude=float(row["longitude"]),
                mes_4g_trim=int(row["mes_4g_trim"]),
                nom_com=row["nom_com"],
                nom_dep=row["nom_dep"],
                nom_op=row["nom_op"],
                nom_reg=row["nom_reg"],
                num_site=row["num_site"],
                site_2g=int(row["site_2g"]),
                site_3g=int(row["site_3g"]),
                site_4g=int(row["site_4g"]),
                site_5g=int(row["site_5g"]),
                site_5g_1800_m_hz=int(row["site_5g_1800_m_hz"]),
                site_5g_2100_m_hz=int(row["site_5g_2100_m_hz"]),
                site_5g_3500_m_hz=int(row["site_5g_3500_m_hz"]),
                site_5g_700_m_hz=int(row["site_5g_700_m_hz"]),
                site_5g_800_m_hz=int(row["site_5g_800_m_hz"]),
                site_DCC=int(row["site_DCC"]),
                site_ZB=int(row["site_ZB"]),
                site_capa_240mbps=int(row["site_capa_240mbps"]),
                site_strategique=int(row["site_strategique"]),
                x=str(row["x"]),
                y=str(row["y"])
            )
            antennes.append(antenne)

        # Insertion en batch
        db.session.bulk_save_objects(antennes)
        db.session.commit()
        print(f"Import terminé : {len(antennes)} lignes ajoutées.")

if __name__ == "__main__":
    import_csv()