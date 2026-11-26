import random
import boboboobo
from boboboobo import types

token = '8792501264:AAFJPgE26cIn_IMQH0Zdanv-PjnwhhfrqTA'

bot = boboboobo.TeleBot(token)

STICKERS = [
    'CAACAgIAAxkBAAER8AhqtANh9rPKXXn22cJbVpQYE1Io9gACUrIAAtUVoUkcZyr9bqoDxD0E',
    'CAACAgIAAxkBAAER8ApqtAOXy1GbDT3KRUiyMQlKC16gHgACa6wAAl2_oEncH209nPR3XT0E',
    'CAACAgIAAxkBAAER8AxqtAPB5dL6Rn2Pt7DPn-C4ZXe7yAACbqwAAl2_oEmwmyIayMbgLD0E',
    'CAACAgIAAxkBAAER8A5qtAPj6_VK1iOlGScqLdelL19VNwACcKwAAl2_oEmtAAEM3e5yQJU9BA',
    'CAACAgIAAxkBAAER8BBqtAS9uUCey1LvwAmjVsC-6qbHPgACfqwAAl2_oEnjS0zVjDoiXj0E',
    'CAACAgIAAxkBAAER8BJqtATZmuOyXWxSA2KTIe0TqIc69AACf6wAAl2_oEkiKfJ4T29iSz0E'
]

@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("BUTTON")
    item2 = types.KeyboardButton("жениться на Бертольде +++")
    markup.add(item1, item2)

    bot.send_message(message.chat.id, 'Привет, пупсик) если заблудился - пиши /help', reply_markup=markup)

@bot.message_handler(commands=['help'])
def help_message(message):
    text = (
            "**Во че умеет этот бот:**\n\n"
            "/start - стартуем и что бы вернуть кнопки\n"
            "/help - вызвать эту справку\n"
            "/sticker - получить секретные стикеры с Бертом\n"
            "/button - спросить, слушает ли он вас\n\n"
            "**А еще можно написать текстом:**\n"
            "'LOL' - узнать мнение бота о себе\n"
            "Попробуй нажать кнопки внизу!!1"
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(commands=['sticker'])
def send_sticker(message):
    random_sticker = random.choice(STICKERS)
    bot.send_sticker(message.chat.id, random_sticker)

@bot.message_handler(commands=['button'])
def button_message(message):
    bot.send_message(message.chat.id, "слушаю, милая))?")

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == "LOL":
        bot.send_message(message.chat.id, "я что, клоун по твоему?")
    elif message.text == "BUTTON":
        bot.send_message(message.chat.id, "ты почему нажал на эту кнопку дура? \nтеперь хер не выйдешь замуж")

    elif message.text == "жениться на Бертольде +++":
        bot.send_message(message.chat.id, "ура вы бойфренд бертика")

bot.infinity_polling()