import telebot

token = "8790633095:AAHRu_xa7eANyPDcGw9KjDY3tCyN_PhNpno" #input your token here
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Я бот по игре \"кто хочет стать миллионером!\"")
    
@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, "Чтобы начать игру, введите команду /play")

@bot.message_handler(commands=['play'])
def play(message):
    bot.send_message(message.chat.id, "Игра началась! Вопрос 1:\n Сколько весит кубометр воды?")
    button1 = telebot.types.InlineKeyboardButton("Тонна", callback_data="answer1")
    button2 = telebot.types.InlineKeyboardButton("Килограмм", callback_data="answer2")
    button3 = telebot.types.InlineKeyboardButton("Пуд", callback_data="answer3")
    button4 = telebot.types.InlineKeyboardButton("Центнер", callback_data="answer4")
    keyboard = telebot.types.InlineKeyboardMarkup()
    keyboard.add(button1, button2)
    keyboard.add(button3, button4)

    bot.send_message(message.chat.id, "Выберите ответ:", reply_markup=keyboard)


@bot.callback_query_handler(func=lambda call: call.data == 'answer1')
def answer1(call):
    bot.send_message(call.message.chat.id, "Правильно!")
    bot.send_message(call.message.chat.id, "Продолжим игру! Вопрос 2:\n Куда по преданию ведут все дороги?")
    button1 = telebot.types.InlineKeyboardButton("В светлое будущее", callback_data="answer3")
    button2 = telebot.types.InlineKeyboardButton("В Афины", callback_data="answer2")
    button3 = telebot.types.InlineKeyboardButton("В Рим", callback_data="answer11")
    button4 = telebot.types.InlineKeyboardButton("В Вавилон", callback_data="answer4")
    keyboard = telebot.types.InlineKeyboardMarkup()
    keyboard.add(button1, button2)
    keyboard.add(button3, button4)

    bot.send_message(call.message.chat.id, "Выберите ответ:", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: call.data == 'answer11')
def answer11(call):
    bot.send_message(call.message.chat.id, "Правильно!")
    bot.send_message(call.message.chat.id, "Продолжим игру! Вопрос 3:\n Кто из этих художников является автором картины \"Опять двойка\"?")
    button1 = telebot.types.InlineKeyboardButton("Илья Репин", callback_data="answer3")
    button2 = telebot.types.InlineKeyboardButton("Казимир Малевич", callback_data="answer2")
    button3 = telebot.types.InlineKeyboardButton("Василий Кандинский", callback_data="answer4")
    button4 = telebot.types.InlineKeyboardButton("Федор Решетников", callback_data="answer111")
    keyboard = telebot.types.InlineKeyboardMarkup()
    keyboard.add(button1, button2)
    keyboard.add(button3, button4)

    bot.send_message(call.message.chat.id, "Выберите ответ:", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: call.data == 'answer111')
def answer111(call):
    bot.send_message(call.message.chat.id, "Правильно!")
    bot.send_message(call.message.chat.id, "Продолжим игру! Вопрос 4:\n Кто из этих знаменитых сыщиков француз?")
    button1 = telebot.types.InlineKeyboardButton("Эркюль Дупэн", callback_data="answer3")
    button2 = telebot.types.InlineKeyboardButton("Артур Конан Дойл", callback_data="answer2")
    button3 = telebot.types.InlineKeyboardButton("Жюль Мегрэ", callback_data="answer1111")
    button4 = telebot.types.InlineKeyboardButton("Огюст Дюпен", callback_data="answer4")
    keyboard = telebot.types.InlineKeyboardMarkup()
    keyboard.add(button1, button2)
    keyboard.add(button3, button4)

    bot.send_message(call.message.chat.id, "Выберите ответ:", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: call.data == 'answer1111')
def answer1111(call):
    bot.send_message(call.message.chat.id, "Правильно!")
    bot.send_message(call.message.chat.id, "Продолжим игру! Вопрос 5:\n Что измеряет счетчик Гейгера?")
    button1 = telebot.types.InlineKeyboardButton("Температуру", callback_data="answer3")
    button2 = telebot.types.InlineKeyboardButton("Излучение", callback_data="answer11111")
    button3 = telebot.types.InlineKeyboardButton("Массу ионов", callback_data="answer2")
    button4 = telebot.types.InlineKeyboardButton("Давление", callback_data="answer4")
    keyboard = telebot.types.InlineKeyboardMarkup()
    keyboard.add(button1, button2)
    keyboard.add(button3, button4)
    
    bot.send_message(call.message.chat.id, "Выберите ответ:", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: call.data == 'answer11111')
def answer11111(call):
    bot.send_message(call.message.chat.id, "Поздравляю! Вы ответили на все вопросы правильно и выиграли миллион!")

@bot.callback_query_handler(func=lambda call: call.data != 'answer1' or call.data != 'answer11' or call.data != 'answer111' or call.data != 'answer1111' or call.data != 'answer11111')
def answer2(call):
    bot.send_message(call.message.chat.id, "Неправильно!")



bot.infinity_polling()