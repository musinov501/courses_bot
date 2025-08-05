from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def course_buttons(courses: list):
    markup = InlineKeyboardMarkup(row_width=2)
    for course_id, name in courses:
        btn = InlineKeyboardButton(name, callback_data=f"course_{course_id}")
        markup.add(btn)
    return markup


def lesson_buttons(lessons: list):
    markup = InlineKeyboardMarkup(row_width=1)
    for lesson_id, theme in lessons:
        btn = InlineKeyboardButton(theme, callback_data=f"lesson_{lesson_id}")
        markup.add(btn)
    return markup


