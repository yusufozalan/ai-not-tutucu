import sqlite3

DB_NAME = "notlar.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row 
    return conn

def tabloları_olustur():
    conn = get_db_connection()
    cursor = conn.cursor()
  
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            ai_summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def not_ekle(title, content, ai_summary=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (title, content, ai_summary) VALUES (?, ?, ?)",
        (title, content, ai_summary)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def tum_notları_getir():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notes ORDER BY created_at DESC")
    notlar = cursor.fetchall()
    conn.close()
    return [dict(row) for row in notlar]

def not_sil(not_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id = ?", (not_id,))
    conn.commit()
    conn.close()
    return True