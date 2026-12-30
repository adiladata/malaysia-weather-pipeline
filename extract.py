# %%
# %%
import requests
import psycopg2
from getpass import getpass

url = "https://api.open-meteo.com/v1/forecast"

cities = {
    "Kuala Lumpur": (3.139, 101.6869),
    "Shah Alam": (3.0733, 101.5185),
    "Seremban": (2.7297, 101.9381),
    "Melaka": (2.1896, 102.2501),
    "Johor Bahru": (1.4927, 103.7414),
    "Kuantan": (3.8077, 103.3260),
    "Kuala Terengganu": (5.3296, 103.1370),
    "Kota Bharu": (6.1254, 102.2381),
    "Ipoh": (4.5975, 101.0901),
    "Penang": (5.4141, 100.3288),
    "Alor Setar": (6.1210, 100.3601),
    "Kangar": (6.4414, 100.1986),
    "Kuching": (1.5533, 110.3592),
    "Kota Kinabalu": (5.9804, 116.0735),
}

conn = psycopg2.connect(
    host="localhost",
    dbname="weather_db",
    user="postgres",
    password=getpass("Password postgres: "),
)
cur = conn.cursor()

# %%
for city, (lat, lon) in cities.items():
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m",
        "timezone": "Asia/Kuala_Lumpur",
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    cur.execute(
        """
        INSERT INTO weather_raw (city, observed_at, temperature_c)
        VALUES (%s, %s, %s)
        ON CONFLICT (city, observed_at) DO NOTHING;
        """,
        (city, data["current"]["time"], data["current"]["temperature_2m"]),
    )
    print(city, data["current"]["temperature_2m"])

conn.commit()


# %%
