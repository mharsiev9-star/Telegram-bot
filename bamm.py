import telebot

bot = telebot.TeleBot('8253844020:AAEyGiAdiAW0M_N3zVVOHNPP2V85skDxdWA')

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id, "Привет! Я бот, который может скачивать видео с ТикТока, YouTube и Instagram. Просто отправь мне ссылку на видео, и я скачаю его для тебя.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    link = message.text
    if "tiktok.com" in link:
        bot.send_message(message.chat.id, "Скачиваю видео с ТикТока...")
        # Add code to download video from TikTok
    elif "youtube.com" in link or "youtu.be" in link:
        bot.send_message(message.chat.id, "Скачиваю видео с YouTube...")
        # Add code to download video from YouTube
    elif "instagram.com" in link:
        bot.send_message(message.chat.id, "Скачиваю видео с Instagram...")
        # Add code to download video from Instagram
    else:
        bot.send_message(message.chat.id, "Извините, я могу скачивать видео только с ТикТока, YouTube и Instagram.")

bot.polling()