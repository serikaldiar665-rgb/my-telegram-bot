import telebot
import os

TOKEN = os.getenv("8469863536:AAHKpxp4y09GNSo0JNuEOrTYJy9s0IARNYI")  # токен возьмём из переменных окружения
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Бот работает 🚀")

if __name__ == "__main__":
    bot.infinity_polling()
