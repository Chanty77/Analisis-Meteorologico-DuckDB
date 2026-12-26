-- CONSULTA 1: Temperatura media y precipitaciones por mes
SELECT
    EXTRACT(YEAR FROM fecha) AS anio,
    EXTRACT(MONTH FROM fecha) AS mes,
    ROUND(AVG(temperature_2m_mean), 2) AS temperatura_media,
    ROUND(SUM(precipitation_sum), 2) AS precipitacion_total
FROM clima
GROUP BY anio, mes
ORDER BY anio, mes;


-- CONSULTA 2: Temperatura máxima registrada por año
SELECT
    EXTRACT(YEAR FROM fecha) AS anio,
    ROUND(MAX(temperature_2m_max), 2) AS temperatura_maxima
FROM clima
GROUP BY anio
ORDER BY anio;


-- CONSULTA 3: Días calurosos con precipitaciones
SELECT
    EXTRACT(YEAR FROM fecha) AS anio,
    COUNT(*) AS cantidad_dias,
    ROUND(AVG(temperature_2m_max), 2) AS temperatura_maxima_promedio
FROM clima
WHERE temperature_2m_max >= 30
  AND precipitation_sum > 0
GROUP BY anio
ORDER BY anio;


-- CONSULTA 4: Cantidad de registros y valores nulos
SELECT
    COUNT(*) AS total_registros,
    COUNT(*) FILTER (
        WHERE temperature_2m_mean IS NULL
    ) AS temperaturas_nulas,
    COUNT(*) FILTER (
        WHERE precipitation_sum IS NULL
    ) AS precipitaciones_nulas
FROM clima;