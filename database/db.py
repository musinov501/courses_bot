import sqlite3


class Database:
    def __init__(self, db_name: str = 'main.db'):
        self.database = db_name



    def execute(self, sql, *args, commit: bool = False, fetchone: bool = False, fetchall: bool = False):
        with sqlite3.connect(self.database) as db:
            cursor = db.cursor()
            if args:
                cursor.execute(sql, args)
            else:
                cursor.execute(sql)

            result = None

            if commit:
                db.commit()

            if fetchone:
                result = cursor.fetchone()
            elif fetchall:
                result = cursor.fetchall()
            return result



    def create_table_courses(self):
        sql = '''CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT,
            description TEXT
            )
        '''
        self.execute(sql, commit=True)


    def insert_course(self, course_name):
        sql = '''INSERT INTO courses(course_name) VALUES(?)'''
        self.execute(sql, course_name, commit=True)


    def create_table_lessons(self):
        sql = '''
            CREATE TABLE IF NOT EXISTS lessons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                theme_name TEXT,
                text TEXT,
                course_id INTEGER,
                FOREIGN KEY(course_id) REFERENCES courses(id)
                )
        '''
        self.execute(sql, commit=True)


    def insert_lesson(self, theme_name, text, course_id):
        sql = '''
            INSERT INTO lessons(theme_name, text, course_id) VALUES(?, ?, ?)
        '''
        self.execute(sql, theme_name, text, course_id, commit=True)


    def get_all_courses(self):
        sql = '''SELECT id, course_name FROM courses'''
        return self.execute(sql, fetchall=True)


    def get_lessons_by_course_id(self, course_id):
        sql = '''SELECT id, theme_name FROM lessons WHERE course_id = ?
        '''
        return self.execute(sql, course_id, fetchall=True)


    def get_lesson_text_by_id(self, lesson_id):
        sql = '''SELECT text FROM lessons WHERE id = ?'''
        result = self.execute(sql, lesson_id, fetchone=True)
        return result[0] if result else "Dars topilmadi"

    def update_course_description(self, course_id: int, description: str):
        sql = "UPDATE courses SET description = ? WHERE id = ?"
        self.execute(sql, description, course_id, commit=True)

    def get_course_by_id(self, course_id: int):
        sql = "SELECT * FROM courses WHERE id = ?"
        return self.execute(sql, course_id, fetchall=True)
