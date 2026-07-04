import json
from information import WEATHER_CODES, get_wind_direction

r = {'latitude': 55.75, 'longitude': 37.625, 'generationtime_ms': 0.057220458984375, 'utc_offset_seconds': 0, 'timezone': 'GMT', 'timezone_abbreviation': 'GMT', 'elevation': 149.0, 'current_weather_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature': '°C', 'windspeed': 'km/h', 'winddirection': '°', 'is_day': '', 'weathercode': 'wmo code'}, 'current_weather': {'time': '2026-07-04T14:00', 'interval': 900, 'temperature': 19.0, 'windspeed': 6.2, 'winddirection': 291, 'is_day': 1, 'weathercode': 80}}

def format_weather(city_name, weater_data):
    current_weather = weater_data['current_weather']
    temperature = current_weather["temperature"]
    temp_unit = weater_data["current_weather_units"]["temperature"]
    weather_code = current_weather["weathercode"]
    weather_text = WEATHER_CODES.get(weather_code, 'Неизвестная погода')
    wind_dir = get_wind_direction(current_weather["winddirection"])
    speed = current_weather["windspeed"]
    
    return f"🌍 г.{city_name}\n🌦 Погода:{weather_text}\n🌡 Температура: {temperature} {temp_unit}\n💨 Ветер: {wind_dir}, {speed} км/ч"


print(format_weather('Нижний Новгород', r))

# 🌍 Нижний Новгород
# 🌦 Погода: переменная облачность
# 🌡 Температура: 18°C
# 💨 Ветер: северо-западный, 12 км/ч