CREATE TABLE IF NOT EXISTS weather_raw (
    city          VARCHAR(50),
    observed_at   TIMESTAMP,
    temperature_c NUMERIC(4,1),
    PRIMARY KEY (city, observed_at)
);
