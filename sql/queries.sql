-- Consultas SQL de ejemplo para el proyecto Capstone

-- Número total de lanzamientos y éxitos por sitio
SELECT launch_site, COUNT(*) AS total_launches,
       SUM(CASE WHEN landing_success = 1 THEN 1 ELSE 0 END) AS successes
FROM spacex_launches
GROUP BY launch_site;

-- Distribución de masas de carga y éxito
SELECT payload_mass_kg, landing_success
FROM spacex_launches;
