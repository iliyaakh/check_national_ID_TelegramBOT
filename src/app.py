import base
import telebot
import api as cc
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot(base.TOKEN)

def create_main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard = True)
    markup.add(KeyboardButton('/check'), KeyboardButton('/us'), KeyboardButton('/help'))
    return markup

@bot.message_handler(commands=['start'])
def send_messade(message):
    bot.send_message(message.chat.id,'welcom to our bot \n for help choose /help from menu', reply_markup = create_main_menu())

@bot.message_handler(commands=['help'])
def send_ma(message):
    bot.reply_to(message,'If you want to check the National ID , select /check from menu.\n' \
    'and if you want to know more about us , select /us from menu.')

@bot.message_handler(commands=['check'])
def national_id(message):
    msg = bot.send_message(message.chat.id, 'Enter base National ID :')
    bot.register_next_step_handler(msg, get_answer)

def get_answer(message):
    try:
        global id
        id = int(message.text)
        answer = cc.get_code(id)
        if answer == 'The number of digits is incorrect':
            bot.send_message(message.chat.id, f'error : {answer}\nselect /check again')
        elif answer is None:
            bot.send_message(message.chat.id, f'network error\nselect /check again')
        elif answer == 'page not finde':
            bot.send_message(message.chat.id, f'request error\nselect /check again')
        else:
            bot.send_message(message.chat.id, answer)
    except ValueError:
        bot.send_message(message.chat.id,"Error : Please use numbers.\n select /check again")

@bot.message_handler(commands = ['us'])
def menu(message):
    key_markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = telebot.types.KeyboardButton('back')
    item2 = telebot.types.KeyboardButton('contact us')
    item3 = telebot.types.KeyboardButton('about us')
    key_markup.add(item1, item2, item3)
    bot.send_message(message.chat.id,'choose item', reply_markup = key_markup)


@bot.message_handler(func = lambda message : True)
def handel_message(message):

    if message.text == 'about us':
        bot.reply_to(message, "You are using one of Iliya's bots. We aim to provide helpful tools for everyday use!")
        
    elif message.text == 'contact us':
        key_markup = telebot.types.InlineKeyboardMarkup(row_width = 1)
        botton1 = telebot.types.InlineKeyboardButton('Telegram', url = 'https://t.me/iliya_12344')
        botton2 = telebot.types.InlineKeyboardButton('Instagram', url = 'https://instagram.com/iliyakh177')
        key_markup.add(botton1, botton2)
        bot.send_message(message.chat.id,'Telegram : @iliya_12344 \n Instagram : @iliyakh177 \n Email : iliyakh660@gmail.com', reply_markup = key_markup)

    elif message.text == 'back':
        key_markup = telebot.types.ReplyKeyboardMarkup()
        bot.send_message(message.chat.id, ' back to menu', reply_markup = create_main_menu())

    else:
        bot.send_message(message.chat.id,"I didn't understand that. Please use the menu or type /help.")


if __name__ == '__main__':
    print('bot created')
    bot.infinity_polling()
