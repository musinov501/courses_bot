from telebot.types import Message
from data.loader import bot, db
from keyboards.default import make_buttons
from keyboards.inline import course_buttons
from config import ADMINS


@bot.message_handler(commands=['start'])
def start(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    full_name = message.from_user.full_name
    full_name = message.from_user.full_name

    if from_user_id in ADMINS:
        # text = f"👨‍💼 Salom, admin {full_name}!\nAdmin panelga xush kelibsiz."
        # bot.send_message(chat_id, text, reply_markup=make_buttons(["Admin buyruqlari"]))
    # else:
        courses = db.get_all_courses()
        text = f"Assalomu alaykum {full_name}!\nQuyidagi kurslardan birini tanlang:"
        if courses:
            bot.send_message(chat_id, text, reply_markup=course_buttons(courses))
        else:
            bot.send_message(chat_id, "Hozircha kurslar mavjud emas. Iltimos, admin kuting.")