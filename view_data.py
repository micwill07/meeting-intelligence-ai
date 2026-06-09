import sqlite3

conn = sqlite3.connect("meeting.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM meetings")

rows = cursor.fetchall()

print(rows)

conn.close()