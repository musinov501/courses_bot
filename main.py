from data.loader import bot, db
import handlers

if __name__ == '__main__':
    db.create_table_courses()
    db.create_table_lessons()
    bot.infinity_polling()