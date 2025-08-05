from telebot.types import Message, ReplyKeyboardRemove, InlineKeyboardButton, InlineKeyboardMarkup
from data.loader import db, bot

from keyboards.default import make_buttons
from keyboards.inline import course_buttons
from config import ADMINS
from .callbacks import  admin_states


COURSES = {}

admin_buttons_names = [
    "➕ Kurs nomini qo'shish",
    "➕ Kursga darslik qo'shish"
]

@bot.message_handler(regexp= "Admin buyruqlari")
def reaction_to_admin(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    if from_user_id in ADMINS:
        bot.send_message(chat_id, "Admin paneli👇👇", reply_markup=make_buttons(admin_buttons_names, back = True))


@bot.message_handler(func=lambda message: message.text == "➕ Kurs nomini qo'shish")
def reaction_to_admin(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    if from_user_id in ADMINS:
        msg = bot.send_message(chat_id, "Kurs nomini kiriting", reply_markup=ReplyKeyboardRemove())
        bot.register_next_step_handler(msg, get_course_name)

def get_course_name(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    COURSES[from_user_id] = {
        'course_name': message.text
    }
    db.insert_course(COURSES[from_user_id]['course_name'])
    msg = bot.send_message(chat_id, "Yana kurs qo'shasizmi?", reply_markup=make_buttons(["Yes", "No"]))
    bot.register_next_step_handler(msg, check_yes_no)


def check_yes_no(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id

    if message.text == "No":
        # course_name = COURSES[from_user_id]['course_name']
        # db.insert_course(course_name)

        del COURSES[from_user_id]
        bot.send_message(chat_id, "Kurslar saqlandi!!", reply_markup=make_buttons(admin_buttons_names, back=True))
    else:
        msg = bot.send_message(chat_id, "Kurs nomini kiriting", reply_markup=ReplyKeyboardRemove())
        bot.register_next_step_handler(msg, get_course_name)



@bot.message_handler(func=lambda message: message.text == "➕ Kursga darslik qo'shish")
def choose_course_to_add_info(message: Message):
    courses = db.get_all_courses()
    if not courses:
        bot.send_message(message.chat.id, "Hozircha kurslar yo'q.")
        return

    markup = InlineKeyboardMarkup(row_width=2)
    for course in courses:
        course_id, course_name = course
        markup.add(InlineKeyboardButton(course_name, callback_data=f"addinfo_{course_id}"))
    bot.send_message(message.chat.id, "Qaysi kursga ma'lumot qo‘shmoqchisiz?", reply_markup=markup)


@bot.message_handler(func=lambda message: message.from_user.id in admin_states)
def save_course_info(message: Message):
    course_id = admin_states.pop(message.from_user.id)
    description = message.text
    db.update_course_description(course_id, description)
    bot.send_message(message.chat.id, "Kurs haqida ma'lumot muvaffaqiyatli saqlandi ✅")
