from utils import send_notification_to_admin
from loader import bot
import handlers


if __name__ == '__main__':
    send_notification_to_admin(bot)
    
    print('bot ishga tushdi')
    bot.infinity_polling()