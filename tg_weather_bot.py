import os
import telebot
import requests

from telebot.types import Message
from weather import find_city, get_weather

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise SystemExit("Не задан BOT_TOKEN. Задай его в терминале: export BOT_TOKEN=...")
 
bot = telebot.TeleBot(token=TOKEN)

@bot.message_handler(commands=['start'])
def cmd_start(message: Message):
    text = (
        "Hi!\n"
        "Напиши /weather <название города>, чтобы узнать погоду в твоем городе!"
    )
    
    bot.reply_to(message=message, text=text)
    
@bot.message_handler(commands=['weather'])
def cmd_weather(message: Message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        bot.reply_to(message=message, text="Формат: /weather Москва")
        return
    city_name = parts[1]
    
    try:
        result = find_city(city_name)
        if result is None:
            bot.reply_to(message=message, text="Город не найден!")
            return
        name, latitude, longitude = result
        weather = get_weather(latitude, longitude)
    except requests.exceptions.RequestException:
        bot.reply_to(message=message, text="Нет соединения с интернетом!")
        return
    
    text = (
        f"Город: {name}\n"
        f"Температура: {weather['temperature_2m']} °C\n"
        f"Ветер: {weather['wind_speed_10m']} км/ч\n"
    )
    
    bot.reply_to(message=message, text=text)

if __name__ == "__main__":
    print("Bot started")
    bot.infinity_polling()