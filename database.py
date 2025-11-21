import sqlite3

bd = sqlite3.connect('2048.sqlite')

cur = bd.cursor()
cur.execute("""
create table if not exists Records(
    score integer
)""")  # создаем таблицу в БД


def insert_result(score):  # записываем новый результат
    cur.execute("""
        insert into RECORDS values(?)
    """, [score])
    bd.commit()  # сохраняем изменения в БД


def get_best_score() -> int:
    cur.execute("SELECT IFNULL(MAX(score), 0) FROM Records")
    return int(cur.fetchone()[0])

