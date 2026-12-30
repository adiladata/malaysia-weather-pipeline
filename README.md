# Malaysia Weather Pipeline

A small data pipeline that collects current temperatures for Kuala Lumpur
and Malaysian state capitals, and stores them in PostgreSQL.

## How it works

1. **Extract:** Python requests current temperature from the Open-Meteo API
2. **Load:** data is inserted into PostgreSQL, skipping duplicates
3. **Transform:** a SQL view shows average, highest and lowest temperature per city

## Tools

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-F29111?style=for-the-badge)
![Requests](https://img.shields.io/badge/Requests-2C5BB4?style=for-the-badge)
![psycopg2](https://img.shields.io/badge/psycopg2-336791?style=for-the-badge)

## Architecture

<img width="922" height="172" alt="malaysia_weather drawio" src="https://github.com/user-attachments/assets/659a8526-a9e9-4019-8ca5-b43190c48496" />


## How to run

1. Create a PostgreSQL database named `weather_db`
2. Run `schema.sql`, then `transform.sql`
3. Install libraries: `python -m pip install -r requirements.txt`
4. Run `python extract.py` and enter your `postgres` password

## What I learned

How to call an API, read JSON responses, and prevent duplicate rows
with a primary key and `ON CONFLICT DO NOTHING`.

## Next steps

Error handling, logging, and daily scheduling.

Weather data by [Open-Meteo](https://open-meteo.com/) (CC BY 4.0).
