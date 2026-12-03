from flask import Flask, request
import telebot
import os

BOT_TOKEN = "9221397158:AAHqMH7lDfOQovdrAV_AupooLszzhLkh1w0"
bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return 'Bot running'

@app.route(f'/{BOT_TOKEN}', methods=['POST'])
def webhook():
    update = telebot.types.Update.de_json(request.get_json())
    bot.process_new_updates([update])
    return 'ok'

@bot.message_handler(commands=['start'])
def start(msg):
    bot.send_message(msg.chat.id, "🎮 Dota Bot OK!")

@bot.message_handler(commands=['meta'])
def meta(msg):
    bot.send_message(msg.chat.id, "🔥 Топ героев")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
