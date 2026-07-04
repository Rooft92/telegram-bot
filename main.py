import telebot
import sqlite3
import requests
import json
from information import WEATHER_CODES, get_wind_direction
import os
from dotenv import load_dotenv
load_dotenv()

# DB SECTION
cities = {}
conn = sqlite3.connect("cities.db")
cursor = conn.cursor()
cursor.execute('SELECT * FROM cities;')
rows = cursor.fetchall()
for row in rows:
    cities[str(row[0])] = {"name": row[1], "lat": row[2], "lon": row[3]}


API_TOKEN = os.getenv('TELEGRAM_TOKEN')  # Get the API token from environment variable

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['pogoda'])
def pogoda(message):
    msg = bot.reply_to(message, MENU_TEXT)
    bot.register_next_step_handler(msg, handle_menu_choice)

MENU_TEXT = ('1 - Получить погоду\n'
             '2 - Показать историю\n'
             '3 - Поиск города по погоде\n'
             '0 - Выход')

def handle_menu_choice(message):
    choice = message.text.strip()
    print(f'User choice: {choice}')
    if choice == '1':
        reply_string = []
        for key in cities:
                reply_string.append(f'{key} - {cities[key]["name"]}')
        reply_string = '\n'.join(reply_string)
        reply_string = reply_string + "\n\nВведите номер города 1-30:"
        msg = bot.reply_to(message, reply_string)
        bot.register_next_step_handler(msg, handle_city_choice)
    elif choice == "0":
        bot.reply_to(message, 'Выход!')
    else:
        msg = bot.reply_to(message, 'Неверный ввод!\n\n' + MENU_TEXT)
        bot.register_next_step_handler(msg, handle_menu_choice)

        

def format_weather(city_name, weater_data):
    current_weather = weater_data['current_weather']
    temperature = current_weather["temperature"]
    temp_unit = weater_data["current_weather_units"]["temperature"]
    weather_code = current_weather["weathercode"]
    weather_text = WEATHER_CODES.get(weather_code, 'Неизвестная погода')
    wind_dir = get_wind_direction(current_weather["winddirection"])
    speed = current_weather["windspeed"]
    
    return f"🌍 г. {city_name}\n🌦 Погода: {weather_text}\n🌡 Температура: {temperature} {temp_unit}\n💨 Ветер: {wind_dir}, {speed} км/ч"


def handle_city_choice(message):
    city_number = message.text.strip()
    if city_number in cities:
        lat = cities[city_number]["lat"]
        lon = cities[city_number]["lon"]
        url_address = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

        r = requests.get(url_address)
        r = json.loads(r.text)

        bot.reply_to(message, format_weather(cities[city_number]["name"], r))

        # current_weather = r.get('current_weather')
        # bot.reply_to(message, f'Температура в городе {cities[city_number]["name"]} сейчас: {current_weather.get("temperature")}{r.get("current_weather_units").get("temperature")}')
    else:
        bot.reply_to(message, 'Такого города нет!')
    

bot.set_my_commands([telebot.types.BotCommand("/pogoda", "Показать погоду 🌦")])
bot.infinity_polling()
