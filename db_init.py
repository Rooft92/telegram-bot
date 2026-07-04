import sqlite3

DB_NAME = "cities.db"

cities = {
    "1": {
        "name": "Москва",
        "lat": 55.7558,
        "lon": 37.6176
    },
    "2": {
        "name": "Нижний Новгород",
        "lat": 56.3287,
        "lon": 44.0020
    },
    "3": {
        "name": "Санкт-Петербург",
        "lat": 59.9311,
        "lon": 30.3609
    },
    "4": {
        "name": "Казань",
        "lat": 55.7961,
        "lon": 49.1064
    },
    "5": {
        "name": "Лондон",
        "lat": 51.5074,
        "lon": -0.1278
    },
    "6": {
        "name": "Париж",
        "lat": 48.8566,
        "lon": 2.3522
    },
    "7": {
        "name": "Берлин",
        "lat": 52.5200,
        "lon": 13.4050
    },
    "8": {
        "name": "Рим",
        "lat": 41.9028,
        "lon": 12.4964
    },
    "9": {
        "name": "Мадрид",
        "lat": 40.4168,
        "lon": -3.7038
    },
    "10": {
        "name": "Нью-Йорк",
        "lat": 40.7128,
        "lon": -74.0060
    },
    "11": {
        "name": "Лос-Анджелес",
        "lat": 34.0522,
        "lon": -118.2437
    },
    "12": {
        "name": "Торонто",
        "lat": 43.6532,
        "lon": -79.3832
    },
    "13": {
        "name": "Токио",
        "lat": 35.6762,
        "lon": 139.6503
    },
    "14": {
        "name": "Пекин",
        "lat": 39.9042,
        "lon": 116.4074
    },
    "15": {
        "name": "Сеул",
        "lat": 37.5665,
        "lon": 126.9780
    },
    "16": {
        "name": "Сингапур",
        "lat": 1.3521,
        "lon": 103.8198
    },
    "17": {
        "name": "Дубай",
        "lat": 25.2048,
        "lon": 55.2708
    },
    "18": {
        "name": "Сидней",
        "lat": -33.8688,
        "lon": 151.2093
    },
    "19": {
        "name": "Каир",
        "lat": 30.0444,
        "lon": 31.2357
    },
    "20": {
        "name": "Рио-де-Жанейро",
        "lat": -22.9068,
        "lon": -43.1729
    },
    "21": {
        "name": "Стамбул",
        "lat": 41.0082,
        "lon": 28.9784
    },
    "22": {
        "name": "Амстердам",
        "lat": 52.3676,
        "lon": 4.9041
    },
    "23": {
        "name": "Прага",
        "lat": 50.0755,
        "lon": 14.4378
    },
    "24": {
        "name": "Вена",
        "lat": 48.2082,
        "lon": 16.3738
    },
    "25": {
        "name": "Варшава",
        "lat": 52.2297,
        "lon": 21.0122
    },
    "26": {
        "name": "Бангкок",
        "lat": 13.7563,
        "lon": 100.5018
    },
    "27": {
        "name": "Мумбаи",
        "lat": 19.0760,
        "lon": 72.8777
    },
    "28": {
        "name": "Буэнос-Айрес",
        "lat": -34.6037,
        "lon": -58.3816
    },
    "29": {
        "name": "Мехико",
        "lat": 19.4326,
        "lon": -99.1332
    },
    "30": {
        "name": "Кейптаун",
        "lat": -33.9249,
        "lon": 18.4241
    }
    }

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS cities (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    lat REAL NOT NULL,
    lon REAL NOT NULL
)
""")

cursor.execute("DELETE FROM cities")

for city_id, city in cities.items():
    cursor.execute(
        "INSERT INTO cities (id, name, lat, lon) VALUES (?, ?, ?, ?)",
        (int(city_id), city["name"], city["lat"], city["lon"])
    )

conn.commit()
conn.close()

print(f"Database created: {DB_NAME}")