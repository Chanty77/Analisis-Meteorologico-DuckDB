from src.extraccion import descargar_datos_climaticos
from src.analisis import ejecutar_analisis


def main():
    print("\nINICIANDO ANÁLISIS METEOROLÓGICO")
    print("-" * 50)

    # 1. Extracción de datos desde Open-Meteo
    ruta_csv = descargar_datos_climaticos()

    # 2. Análisis de datos mediante DuckDB y SQL
    ejecutar_analisis(ruta_csv)

    print("\n" + "-" * 50)
    print("PROCESO FINALIZADO CORRECTAMENTE")


if __name__ == "__main__":
    main()