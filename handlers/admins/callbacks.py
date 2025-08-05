from data.loader import db, bot
from telebot.types import CallbackQuery
admin_states = {}

@bot.callback_query_handler(func=lambda call: call.data.startswith("addinfo_"))
def ask_for_course_info(call: CallbackQuery):
    course_id = int(call.data.split("_")[1])
    admin_states[call.from_user.id] = course_id
    bot.send_message(call.message.chat.id, "Iltimos, kurs haqida ma'lumotni yuboring:")
