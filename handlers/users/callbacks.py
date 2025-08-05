
from telebot.types import CallbackQuery
from data.loader import db, bot
from keyboards.inline import lesson_buttons

# @bot.callback_query_handler(func=lambda call: call.data.startswith("course_"))
# def show_lessons(call: CallbackQuery):
#     course_id = int(call.data.split("_")[1])
#     lessons = db.get_lessons_by_course_id(course_id)
#     if lessons:
#         bot.send_message(call.message.chat.id, "Darslardan birini tanlang:", reply_markup=lesson_buttons(lessons))
#     else:
#         bot.send_message(call.message.chat.id, "Bu kursga hozircha darslar qo‘shilmagan.")

@bot.callback_query_handler(func=lambda call: call.data.startswith("lesson_"))
def show_lesson_text(call: CallbackQuery):
    lesson_id = int(call.data.split("_")[1])
    text = db.get_lesson_text_by_id(lesson_id)
    bot.send_message(call.message.chat.id, text)


@bot.callback_query_handler(func=lambda call: call.data.startswith("course_"))
def show_course_info(call: CallbackQuery):
    course_id = int(call.data.split("_")[1])
    course = db.get_course_by_id(course_id)
    if course:
        name, description = course[1], course[2]  # assuming (id, name, description)
        bot.send_message(call.message.chat.id, f"📘 {name}\n\n{description or 'Maʼlumot mavjud emas.'}")
    else:
        bot.send_message(call.message.chat.id, "Kurs topilmadi.")
