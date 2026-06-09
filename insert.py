import sqlite3

conn = sqlite3.connect("meeting.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS meetings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project TEXT,
    owner TEXT,
    task TEXT,
    deadline TEXT,
    blocker TEXT,
    risk TEXT,
    priority TEXT
)
""")

conn.commit()

conn.close()


from database import insert_meeting

insert_meeting(
    project="Payment Integration",
    owner="Rahul",
    task="Coordinate backend team",
    deadline="Friday",
    blocker="Vendor API unstable",
    risk="Phase 2 delay",
    priority="High"
)

print("Inserted successfully!")