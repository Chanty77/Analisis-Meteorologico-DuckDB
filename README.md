# Análisis de Datos Meteorológicos con DuckDB y SQL

## Descripción

Proyecto de análisis de datos meteorológicos históricos de la Ciudad de Buenos Aires, utilizando Python, DuckDB y SQL.

El objetivo es obtener información sobre temperaturas, precipitaciones y comportamiento climático mediante consultas analíticas sobre datos históricos.

El proyecto utiliza DuckDB como motor analítico embebido, consultando directamente archivos CSV sin necesidad de crear una base de datos binaria.

## Fuente de datos

Los datos se obtienen mediante la API histórica de [Open-Meteo](https://open-meteo.com/).

- Ubicación: Buenos Aires, Argentina.
- Latitud: -34.6037.
- Longitud: -58.3816.
- Período analizado: 2020–2025.
- Frecuencia: diaria.
- Registros obtenidos: 2.192.

## Tecnologías utilizadas

- Python
- DuckDB
- SQL
- Pandas
- Requests
- PyArrow
- CSV y Parquet

## Estructura del proyecto

```text
Analisis-Meteorologico-DuckDB/
│
├── data/
│   └── clima_buenos_aires.csv
│
├── output/
│   ├── promedios_mensuales.csv
│   ├── promedios_mensuales.parquet
│   ├── maximas_anuales.csv
│   ├── maximas_anuales.parquet
│   ├── dias_calidos_lluviosos.csv
│   ├── dias_calidos_lluviosos.parquet
│   ├── control_calidad.csv
│   └── control_calidad.parquet
│
├── sql/
│   └── consultas.sql
│
├── src/
│   ├── __init__.py
│   ├── extraccion.py
│   └── analisis.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Consultas analíticas

Se desarrollaron cuatro consultas SQL:

1. **Promedios mensuales:** calcula la temperatura media y las precipitaciones acumuladas por mes y año.
2. **Máximas anuales:** identifica la temperatura máxima registrada en cada año.
3. **Días calurosos con precipitaciones:** contabiliza los días con temperaturas máximas iguales o superiores a 30 °C y precipitaciones mayores a cero.
4. **Control de calidad:** verifica la cantidad de registros y los valores nulos de las variables analizadas.

## Principales resultados

- Se procesaron 2.192 registros meteorológicos.
- No se encontraron valores nulos en temperaturas medias ni precipitaciones.
- La temperatura máxima más elevada del período fue de 38,9 °C, registrada en 2022.
- El año 2025 presentó 16 días calurosos con precipitaciones.
- Marzo de 2024 registró 276,9 mm de precipitaciones acumuladas.

## Instalación y ejecución

Clonar el repositorio:

```bash
git clone https://github.com/Chanty77/Analisis-Meteorologico-DuckDB.git
cd Analisis-Meteorologico-DuckDB
```

Instalar dependencias:

```bash
py -m pip install -r requirements.txt
```

Ejecutar el proyecto:

```bash
py main.py
```

El programa descarga los datos desde Open-Meteo, ejecuta las consultas mediante DuckDB y genera los resultados en formatos CSV y Parquet dentro de la carpeta `output/`.

## Decisiones técnicas

- Se utiliza DuckDB en memoria para evitar archivos de bases de datos binarios.
- Las consultas SQL trabajan directamente sobre el archivo CSV mediante `read_csv_auto`.
- La extracción y el análisis están separados en módulos para facilitar el mantenimiento.
- Los resultados se exportan en CSV y Parquet para permitir su reutilización en otras herramientas de análisis.
- Los datos descargados y los resultados generados no se incluyen en el repositorio, ya que pueden reproducirse ejecutando el proyecto.

## Autor

**Chanty77**

GitHub: [github.com/Chanty77](https://github.com/Chanty77)

Proyecto desarrollado como práctica de análisis de datos con Python, DuckDB y SQL.