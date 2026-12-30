import sqlite3

DEFAULT_SCHEMA = "Table users(id, name, age, city, signup_date)"

def get_connection(db_path="demo_business.db"):
    conn = sqlite3.connect(db_path, check_same_thread=False)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS users")
    cur.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER,
            city TEXT,
            signup_date TEXT
        )
    """)
    rows = [
        (1, "Aarav Sharma", 28, "Bangalore", "2026-10-15"),
        (2, "Priya Verma", 22, "Indore", "2026-11-20"),
        (3, "Rohan Mehta", 34, "Mumbai", "2026-09-05"),
        (4, "Sneha Iyer", 29, "Chennai", "2026-12-10"),
        (5, "Kabir Patel", 24, "Pune", "2026-12-25"),
        (6, "Ananya Joshi", 31, "Bangalore", "2026-08-19"),
    ]
    cur.executemany("INSERT INTO users VALUES (?, ?, ?, ?, ?)", rows)
    conn.commit()
    return conn