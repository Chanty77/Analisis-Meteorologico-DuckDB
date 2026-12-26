
import duckdb
from pathlib import Path


def ejecutar_analisis(ruta_csv):
    ruta_proyecto = Path(__file__).resolve().parents[1]
    ruta_sql = ruta_proyecto / "sql" / "consultas.sql"
    ruta_output = ruta_proyecto / "output"
    ruta_output.mkdir(exist_ok=True)

    conexion = duckdb.connect()

    ruta_csv = str(ruta_csv).replace("\\", "/")

    conexion.execute(f"""
        CREATE OR REPLACE VIEW clima AS
        SELECT
            CAST(time AS DATE) AS fecha,
            ubicacion,
            TRY_CAST(temperature_2m_max AS DOUBLE) AS temperature_2m_max,
            TRY_CAST(temperature_2m_min AS DOUBLE) AS temperature_2m_min,
            TRY_CAST(temperature_2m_mean AS DOUBLE) AS temperature_2m_mean,
            TRY_CAST(precipitation_sum AS DOUBLE) AS precipitation_sum
        FROM read_csv_auto('{ruta_csv}')
    """)

    contenido_sql = ruta_sql.read_text(encoding="utf-8")
    consultas = [
        consulta.strip()
        for consulta in contenido_sql.split(";")
        if consulta.strip()
    ]

    nombres = [
        "promedios_mensuales",
        "maximas_anuales",
        "dias_calidos_lluviosos",
        "control_calidad"
    ]

    for nombre, consulta in zip(nombres, consultas):
        print(f"\n{'=' * 60}")
        print(nombre.upper())
        print("=" * 60)

        resultado = conexion.execute(consulta).df()
        print(resultado.to_string(index=False))

        # Exportar resultados a CSV
        ruta_resultado_csv = ruta_output / f"{nombre}.csv"
        resultado.to_csv(ruta_resultado_csv, index=False)

        # Exportar resultados a Parquet
        ruta_resultado_parquet = ruta_output / f"{nombre}.parquet"
        resultado.to_parquet(ruta_resultado_parquet, index=False)

        print(f"Archivos guardados: {nombre}.csv y {nombre}.parquet")

    conexion.close()
    print("\nExportación de resultados finalizada.")
