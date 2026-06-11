import sqlite3

def init_db():
    conn = sqlite3.connect("ctf.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS solved (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            challenge_id INTEGER NOT NULL,
            points INTEGER NOT NULL,
            UNIQUE(username, challenge_id)
        )
    """)

    conn.commit()
    conn.close()
    print("database creato!")

init_db()