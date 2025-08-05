from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from data.loader import db, bot
from typing import Optional
from config import ADMINS




def make_buttons(names: list, row_width: int = 2, back: bool = False, admin_id: Optional[int] = None):
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=row_width)
    buttons = []
    for name in names:
        btn = KeyboardButton(name)
        buttons.append(btn)
    markup.add(*buttons)


    if admin_id in ADMINS:
        btn = KeyboardButton("️Admin buyruqlari")
        markup.add(btn)

    if back:
        btn = KeyboardButton("⬅️Ortga")
        markup.add(btn)

    return markup





