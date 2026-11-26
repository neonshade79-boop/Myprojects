import telebot
from telebot import types
import time

BOT_TOKEN = '8792501264:AAFJPgE26cIn_IMQH0Zdanv-PjnwhhfrqTA'
bot = telebot.TeleBot(BOT_TOKEN)
users_water = {}


@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    if chat_id not in users_water:
        users_water[chat_id] = {
            'drank': 0,
            'goal': 2000,
            'interval_hours': 2,
            'last_time': time.time()
        }
    text = (
        "Привет! Я бот для контроля водного баланса! \n\n"
        "Выпей воды и нажми на удобную кнопку со стаканом или используй команды:\n"
        " /setreminder 1 — настроить напоминание (например, каждый 1 час)\n"
        " /drank 300 — записать выпитую воду (мл)\n"
        " /status — узнать сколько выпито"
    )

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        types.KeyboardButton("Стакан (250 мл)"),
        types.KeyboardButton("Кружка (400 мл)"),
        types.KeyboardButton("Бутылка (500 мл)"),
        types.KeyboardButton("Статус")
    )
    bot.send_message(chat_id, text, reply_markup=markup, parse_mode='Markdown')


@bot.message_handler(commands=['setreminder'])
def set_reminder(message):
    chat_id = message.chat.id
    if chat_id not in users_water:
        users_water[chat_id] = {'drank': 0, 'goal': 2000, 'interval_hours': 2, 'last_time': time.time()}
    try:
        parts = message.text.split()
        hours = int(parts[1])
        users_water[chat_id]['interval_hours'] = hours
        users_water[chat_id]['last_time'] = time.time()  # сбрасываем таймер
        bot.reply_to(message, f"Таймер обновлен! Буду напоминать каждые {hours} ч.")
    except (IndexError, ValueError):
        bot.reply_to(message, "Укажи число часов. Пример: /setreminder 2", parse_mode='Markdown')


# обработчик сообщений и кнопок
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = message.chat.id
    if chat_id not in users_water:
        users_water[chat_id] = {'drank': 0, 'goal': 2000, 'interval_hours': 2, 'last_time': time.time()}
    user_data = users_water[chat_id]
    current_time = time.time()
    interval_seconds = user_data['interval_hours'] * 3600
    if current_time - user_data['last_time'] >= interval_seconds:
        bot.send_message(chat_id, "Прошло много времени! Не забудь выпить стакан воды и отметить его.")
        user_data['last_time'] = current_time

    text = message.text
    added_ml = 0

    if "Стакан (250 мл)" in text:
        added_ml = 250
    elif "Кружка (400 мл)" in text:
        added_ml = 400
    elif "Бутылка (500 мл)" in text:
        added_ml = 500
    elif text == "Статус" or text == "/status":
        show_status(message)
        return
    elif text.startswith('/drank'):
        try:
            parts = text.split()
            added_ml = int(parts[1])
        except (IndexError, ValueError):
            bot.reply_to(message, "Укажи мл. Пример: /drank 300", parse_mode='Markdown')
            return
    elif text.startswith('/start') or text.startswith('/setreminder'):
        return
    else:
        bot.reply_to(message, "Используй кнопки меню или команды /status и /setreminder.")
        return
    if added_ml > 0:
        user_data['drank'] += added_ml
        user_data['last_time'] = time.time()  # сбрасываем таймер, раз человек попил воды
        current = user_data['drank']
        goal = user_data['goal']
        bot.reply_to(message, f"Записано: +{added_ml} мл!\nВсего за сегодня: {current} / {goal} мл")


def show_status(message):
    chat_id = message.chat.id
    current = users_water[chat_id]['drank']
    goal = users_water[chat_id]['goal']
    left = goal - current
    if left > 0:
        bot.reply_to(message, f"Твой прогресс:\nВыпито: {current} мл из {goal} мл.\nОсталось: {left} мл. Пей водичку!)")
    else:
        bot.reply_to(message, f"Хороший(-ая) девочка/мальчик) Норма на сегодня выполнена ({current} мл)!")


if __name__ == '__main__':
    bot.polling()