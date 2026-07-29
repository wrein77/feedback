import os
import telebot

TOKEN = os.getenv("8855323736:AAFGfe16FDV6BuNTGfc12_FVXNkbiMndVak")
ADMIN_ID = 6131629843

bot = telebot.TeleBot(TOKEN)

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Привет!\n\nНапиши сообщение, и жди ответ."
    )


@bot.message_handler(func=lambda m: m.chat.id != ADMIN_ID)
def user_message(message):
    text = (
        "📩 Новое сообщение\n\n"
        f"👤 {message.from_user.first_name}\n"
        f"🆔 {message.from_user.id}\n\n"
        f"💬 {message.text}"
    )

    sent = bot.send_message(ADMIN_ID, text)

    users[sent.message_id] = message.chat.id

    bot.send_message(
        message.chat.id,
        "✅ Сообщение отправлено!"
    )


@bot.message_handler(func=lambda m: m.chat.id == ADMIN_ID)
def admin_reply(message):
    if message.reply_to_message:
        msg_id = message.reply_to_message.message_id

        if msg_id in users:
            bot.send_message(
                users[msg_id],
                "📩 Ответ администрации:\n\n" + message.text
            )


print("Bot started")
bot.infinity_polling()
