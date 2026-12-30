CREATE OR REPLACE VIEW city_temperature_summary AS
SELECT 
	city, 
	ROUND(AVG(temperature_c),1) AS avg_temp,
	MAX(temperature_c)  AS highest_temp,
	MIN(temperature_c) AS lowest_temp,
	COUNT(*) AS total_readings
FROM weather_raw
GROUP BY city
ORDER BY avg_temp DESC;
