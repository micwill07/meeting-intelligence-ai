import sqlite3

# Create database and table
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


# Function to insert data
def insert_meeting(project, owner, task, deadline, blocker, risk, priority):

    conn = sqlite3.connect("meeting.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO meetings
    (project, owner, task, deadline, blocker, risk, priority)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (project, owner, task, deadline, blocker, risk, priority))

    conn.commit()
    conn.close()


# Function to get tasks by owner
def get_tasks_by_owner(owner):

    conn = sqlite3.connect("meeting.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT task, deadline FROM meetings WHERE owner=?",
        (owner,)
    )

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]