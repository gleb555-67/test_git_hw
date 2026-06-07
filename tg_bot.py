import config
import random
from random import choice
import telebot
from telebot import apihelper
apihelper.proxy = {'https': 'socks5://127.0.0.1:9150'}

bot = telebot.TeleBot('8983761736:AAFzkWX2uiL1sLO5PbYVSJfS6YFs2NkhrDE')

quotes = [
    "«Единственный способ делать великую работу — любить то, что ты делаешь.» — Стив Джобс",
    "«Код — это как стихи. Неважно, сколько строк, важно, сколько смысла.» ",
    "«Простота — это высшая сложность.» — Леонардо да Винчи",
    "«Умный человек учится на чужих ошибках, мудрый — на своих.» — народная мудрость",
    "«Лучшее время посадить дерево было 20 лет назад. Следующее лучшее время — сегодня.» — китайская пословица"
]

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет!")

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)


# Обработчик команды /quote
@bot.message_handler(commands=['quote'])
def send_quote(message):
    quote = random.choice(quotes)
    bot.reply_to(message, quote)
print("Бот запущен..")
bot.infinity_polling()