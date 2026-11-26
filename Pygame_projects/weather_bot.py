import telebot
import requests
from telebot import types

TELE_BOT_TOKEN = '8792501264:AAFJPgE26cIn_IMQH0Zdanv-PjnwhhfrqTA'
WEATHER_API_KEY = 'c7ffcbf4ce3107ddf97fe05facaf2b7c'

bot = telebot.TeleBot(TELE_BOT_TOKEN)

def get_weather(city):
    try:
        url = f'http://api.weatherapi.com/v1/current.json?key=c7ffcbf4ce3107ddf97fe05facaf2b7c&q={city}'
        response = requests.get(url)
        data = response.json()

        if 'error' not in data:
            location = data['location']['name']
            country = data['location']['country']
            current = data['current']
            weather_desc = current['condition']['text']
            temp = current['temp_c']
            humidity = current['humidity']
            wind_speed = current['wind_kmh']
            weather_report = (
                f"Current weather in {location}, {country}: \n"
                f"Description: {weather_desc}\n"
                f"Temperature: {temp} C\n"
                f"Humidity: {humidity} %\n"
                f"Wind speed: {wind_speed} km/h"
            )
        else:
            weather_report = "Error: город не найден. Проверьте правильность написания и попробуйте снова. "
    except Exception:
        weather_report = "Error: can not report weather"
    return weather_report

def make_city_keyboard():
    marcup = types.InlineKeyboardButton(row_width=3)
    marcup.add(
        types.InlineKeyboardButton("Astana", callback_data="city_Astana"),
        types.InlineKeyboardButton("Almaty", callback_data="city_Almaty"),
        types.InlineKeyboardButton("London", callback_data="city_London")
    )
    return marcup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "Привет!Я бот по-погодовскому: напиши название города и я покажу тебе его текущую погоду!"
    )
    bot.send_message(message.chat.id, text, reply_marcup=make_city_keyboard())

@bot.callback_query_handler(func=lambda call: call.data.startswith('city_'))
def callback_city(call):
    city = call.data.split('_')[1]
    weather_report = get_weather(city)

    bot.edit_message_text(
        text=weather_report,
        chat_id=call.message.chat.id,
        message_id=call.message.messag_id
    )
    bot.answere_callback_query(call.id)

@bot.message_handler(func = lambda message: True)
def send_weather(message):
    city = message.text.strip()
    weather_report = get_weather(city)
    bot.reply_to(message, weather_report)

if __name__ == '__main__':
    bot.polling()