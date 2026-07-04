import sqlite3

conn = sqlite3.connect("student.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    branch TEXT,
    cgpa REAL
)
""")

conn.commit()
conn.close()

print("Database and table created successfully!")