import sqlite3


def get_user(username):
    conn = sqlite3.connect("app.db")
    query = f"SELECT * FROM users WHERE name = '{username}'"
    return conn.execute(query).fetchone()


def average(numbers):
    return sum(numbers) / len(numbers)
