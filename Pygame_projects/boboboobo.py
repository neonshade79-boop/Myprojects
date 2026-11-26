import telebot
from telebot import types
import requests

BOT_TOKEN = '8792501264:AAFJPgE26cIn_IMQH0Zdanv-PjnwhhfrqTA'
API_KEY = 'f4ad9e3e721ccf8af535f74c'

bot = telebot.TeleBot(BOT_TOKEN)

CURRENCIES = ['USD', 'EUR', 'RUB', 'KZT', 'TRY', 'CNY']

user_data = {}

def get_exchange_rate(base_currency, target_currency):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data['conversion_rates'].get(target_currency)
    return None

def make_currency_keyboard(prefix):
    markup = types.InlineKeyboardMarkup(row_width=3)
    buttons = [
        types.InlineKeyboardButton(curr, callback_data=f"{prefix}_{curr}")
        for curr in CURRENCIES]
    markup.add(*buttons)
    return markup

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "Привет, пупс! \nЭто бот для конвертации валют)\nНапиши /help, если не знвешь как пользоваться")

@bot.message_handler(commands=['help'])
def help_message(message):
    text = (
        "Инструкция по использованию бота:\n\n"
        "Как конвертировать валюту:\n"
        "Через кнопки (удобно):\n"
        "Напиши `/convert 100` — бот предложит выбрать валюты по кнопкам\n\n"
        "2. Быстрый способ (в одну строку):\n"
        "Напиши`/convert 100 USD KZT` — бот сразу посчитает результат\n\n"
        "Доступные команды:\n"
        "• /start — Перезапустить бота\n"
        "• /help — Показать эту справку\n"
        "• /convert — Начать конвертацию валюты")
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(commands=['convert'])
def convert_currency(message):
    try:
        parts = message.text.split()
        if len(parts) < 2:
            bot.reply_to(message, 'Укажите сумму! Пример: `/convert 100`', parse_mode='Markdown')
            return

        amount = float(parts[1])
        user_data[message.chat.id] = {'amount': amount}
        bot.send_message(
            message.chat.id,
            f"Summ: {amount} \nChoooose: исходную валюту:",
            reply_markup=make_currency_keyboard('base'),
            parse_mode='Markdown')
    except ValueError:
        bot.reply_to(message, "Summa должна быть числом, примерно как `/convert 100`")

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    chat_id = call.message.chat.id
    if chat_id not in user_data:
        bot.answer_callback_query(call.id, "Сессия истеклa... Напиши /convert заново.")
        return
    if call.data.startswith('base_'):
        base_curr = call.data.split('_')[1]
        user_data[chat_id]['base'] = base_curr
        bot.edit_message_text(
            f"Конвертиритемртем: {user_data[chat_id]['amount']} {base_curr}\nТеперь выбери целевую валюту:",
            chat_id=chat_id,
            message_id=call.message.message_id,
            reply_markup=make_currency_keyboard('target'),
            parse_mode='Markdown')

    elif call.data.startswith('target_'):
        target_curr = call.data.split('_')[1]
        base_curr = user_data[chat_id]['base']
        amount = user_data[chat_id]['amount']
        rate = get_exchange_rate(base_curr, target_curr)
        if rate:
            result = amount * rate
            bot.edit_message_text(
                f" Резульtatish:\n{amount} {base_curr} = **{result:.2f} {target_curr}**",
                chat_id=chat_id,
                message_id=call.message.message_id,
                parse_mode='Markdown')
        else:
            bot.edit_message_text(
                "ERROR получения курса валют(",
                chat_id=chat_id,
                message_id=call.message.message_id)

        del user_data[chat_id]
    bot.answer_callback_query(call.id)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, 'Напиши /convert и сумму, например: `/convert 500`', parse_mode='Markdown')

if __name__ == '__main__':
    bot.infinity_polling()