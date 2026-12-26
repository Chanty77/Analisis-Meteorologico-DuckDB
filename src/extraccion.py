import requests
import pandas as pd
from pathlib import Path


def descargar_datos_climaticos():
    url = "https://archive-api.open-meteo.com/v1/archive"

    parametros = {
        "latitude": -34.6037,
        "longitude": -58.3816,
        "start_date": "2020-01-01",
        "end_date": "2025-12-31",
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "temperature_2m_mean",
            "precipitation_sum"
        ],
        "timezone": "America/Argentina/Buenos_Aires"
    }

    respuesta = requests.get(url, params=parametros, timeout=60)
    respuesta.raise_for_status()

    datos = respuesta.json()

    if "daily" not in datos:
        raise ValueError("La API no devolvió datos climáticos.")

    df = pd.DataFrame(datos["daily"])
    df["ubicacion"] = "Buenos Aires"

    ruta = Path(__file__).resolve().parents[1] / "data" / "clima_buenos_aires.csv"
    ruta.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta, index=False, encoding="utf-8")

    print(f"Datos descargados correctamente: {len(df)} registros.")
    print(f"Archivo guardado en: {ruta}")

    return ruta