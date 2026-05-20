from loader import bot, db
from telebot import types


@bot.message_handler(commands=["start"])
def start_handler(message: types.Message):
    
    bot.send_message(message.from_user.id, "assalomu alaykum, anonim suhbat botga xush kelibsiz!")
    
    db.register_user(
        user_id=message.from_user.id,
        username=message.from_user.username,
        full_name=message.from_user.first_name
    )