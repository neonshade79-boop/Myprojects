import requests
import telebot
from telebot import types

BOT_TOKEN = '8792501264:AAFJPgE26cIn_IMQH0Zdanv-PjnwhhfrqTA'
API_KEY = 'f4ad9e3e721ccf8af535f74c'

bot = telebot.TeleBot(BOT_TOKEN)

CURRENCIES = ['USD', 'EUR', 'RUB', 'KZT', 'TRY', 'CNY', 'GBP', 'JPY', 'CHF', 'CAD', 'AUD']

user_data = {}

TEXTS = {
    'ru': {
        'welcome': (
            'Привет! Я бот для конвертации валют и курсов.\n\n'
            'Команды:\n'
            '• /convert — Конвертировать сумму\n'
            '• /rate — Узнать курс между валютами\n'
            '• /lang — Сменить язык (РУС/ENG)'
        ),
        'ask_amount': 'Введите нужную вам сумму для конвертации:',
        'ask_base': 'Выберите исходную валюту:',
        'ask_target': 'Выберите целевую валюту:',
        'error_num': 'Пожалуйста, введите число!',
        'error_curr': 'Неверная валюта из списка.',
        'error_api': 'Ошибка при получении данных от API.',
        'lang_changed': 'Язык успешно изменен на русский!',
        'result': '{amount} {base} = {converted:.2f} {target}',
        'rate_result': 'Текущий курс: 1 {base} = {rate:.4f} {target}',
    },
    'en': {
        'welcome': (
            'Hello! I am a currency and exchange rate bot.\n\n'
            'Commands:\n'
            '• /convert — Convert amount\n'
            '• /rate — Check exchange rate\n'
            '• /lang — Change language (RU/ENG)'
        ),
        'ask_amount': 'Enter the amount you want to convert:',
        'ask_base': 'Select the base currency:',
        'ask_target': 'Select the target currency:',
        'error_num': 'Please, enter a valid number!',
        'error_curr': 'Invalid currency selected.',
        'error_api': 'Error fetching data from API.',
        'lang_changed': 'Language successfully changed to English!',
        'result': '{amount} {base} = {converted:.2f} {target}',
        'rate_result': 'Current rate: 1 {base} = {rate:.4f} {target}',
    },
}


def get_lang(chat_id):
    if chat_id not in user_data:
        user_data[chat_id] = {'lang': 'ru'}
    return user_data[chat_id].get('lang', 'ru')


def get_exchange_rate(base_currency, target_currency):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"
    response = requests.get(url)
    if response.status_code == 200:
        rates = response.json().get('conversion_rates', {})
        return rates.get(target_currency)
    return None


@bot.message_handler(commands=['start', 'help'])
def welcome(message):
    lang = get_lang(message.chat.id)
    bot.reply_to(message, TEXTS[lang]['welcome'])


@bot.message_handler(commands=['lang'])
def change_language(message):
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add('🇷🇺 Русский', '🇬🇧 English')
    bot.send_message(message.chat.id, 'Выберите язык / Choose language:', reply_markup=markup)
    bot.register_next_step_handler(message, process_language_choice)


def process_language_choice(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        user_data[chat_id] = {}
    if 'Русский' in message.text:
        user_data[chat_id]['lang'] = 'ru'
    elif 'English' in message.text:
        user_data[chat_id]['lang'] = 'en'
    lang = get_lang(chat_id)
    bot.send_message(chat_id, TEXTS[lang]['lang_changed'])


@bot.message_handler(commands=['convert'])
def start_conversion(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        user_data[chat_id] = {'lang': 'ru'}
    user_data[chat_id]['mode'] = 'convert'
    lang = user_data[chat_id]['lang']
    bot.send_message(chat_id, TEXTS[lang]['ask_amount'])
    bot.register_next_step_handler(message, process_amount)


def process_amount(message):
    chat_id = message.chat.id
    lang = get_lang(chat_id)
    try:
        amount = float(message.text)
        user_data[chat_id]['amount'] = amount
        markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        for currency in CURRENCIES:
            markup.add(currency)
        bot.send_message(chat_id, TEXTS[lang]['ask_base'], reply_markup=markup)
        bot.register_next_step_handler(message, process_base_currency)
    except ValueError:
        bot.reply_to(message, TEXTS[lang]['error_num'])


def process_base_currency(message):
    chat_id = message.chat.id
    lang = get_lang(chat_id)
    base_currency = message.text.upper()
    if base_currency in CURRENCIES:
        user_data[chat_id]['base_currency'] = base_currency
        markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        for currency in CURRENCIES:
            markup.add(currency)
        bot.send_message(chat_id, TEXTS[lang]['ask_target'], reply_markup=markup)
        bot.register_next_step_handler(message, process_target_currency)
    else:
        bot.send_message(chat_id, TEXTS[lang]['error_curr'])


def process_target_currency(message):
    chat_id = message.chat.id
    lang = get_lang(chat_id)
    target_currency = message.text.upper()
    if target_currency in CURRENCIES:
        user_data[chat_id]['target_currency'] = target_currency
        amount = user_data[chat_id]['amount']
        base_currency = user_data[chat_id]['base_currency']
        exchange_rate = get_exchange_rate(base_currency, target_currency)
        if exchange_rate:
            converted_amount = amount * exchange_rate
            text = TEXTS[lang]['result'].format(
                amount=amount, base=base_currency, converted=converted_amount, target=target_currency
            )
            bot.send_message(chat_id, text)
        else:
            bot.send_message(chat_id, TEXTS[lang]['error_api'])
    else:
        bot.send_message(chat_id, TEXTS[lang]['error_curr'])


@bot.message_handler(commands=['rate'])
def start_rate(message):
    chat_id = message.chat.id
    if chat_id not in user_data:
        user_data[chat_id] = {'lang': 'ru'}
    lang = user_data[chat_id]['lang']
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    for currency in CURRENCIES:
        markup.add(currency)
    bot.send_message(chat_id, TEXTS[lang]['ask_base'], reply_markup=markup)
    bot.register_next_step_handler(message, process_rate_base)


def process_rate_base(message):
    chat_id = message.chat.id
    lang = get_lang(chat_id)
    base_currency = message.text.upper()
    if base_currency in CURRENCIES:
        user_data[chat_id]['base_currency'] = base_currency
        markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        for currency in CURRENCIES:
            markup.add(currency)
        bot.send_message(chat_id, TEXTS[lang]['ask_target'], reply_markup=markup)
        bot.register_next_step_handler(message, process_rate_target)
    else:
        bot.send_message(chat_id, TEXTS[lang]['error_curr'])


def process_rate_target(message):
    chat_id = message.chat.id
    lang = get_lang(chat_id)
    target_currency = message.text.upper()
    if target_currency in CURRENCIES:
        base_currency = user_data[chat_id]['base_currency']
        rate = get_exchange_rate(base_currency, target_currency)
        if rate:
            text = TEXTS[lang]['rate_result'].format(base=base_currency, rate=rate, target=target_currency)
            bot.send_message(chat_id, text)
        else:
            bot.send_message(chat_id, TEXTS[lang]['error_api'])
    else:
        bot.send_message(chat_id, TEXTS[lang]['error_curr'])


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    lang = get_lang(message.chat.id)
    bot.reply_to(message, "UNKNOWN COMMAND / Неизвестная команда. Используйте /help")

if __name__ == '__main__':
    bot.polling()