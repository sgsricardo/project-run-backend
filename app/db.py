import sqlite3

DB_PATH = "challenge.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS challenge_state (
        user_id TEXT,
        challenge_id TEXT,
        total_virtual_distance REAL,
        last_status TEXT,
        PRIMARY KEY (user_id, challenge_id)
    )
    """)

    conn.commit()
    conn.close()
