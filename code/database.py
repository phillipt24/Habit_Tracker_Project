# I have neither given nor received unauthorized assistance on this assignment.
# During the preparation of this assignment, Phillip Truong used ChatGPT in Research and Debugging to Brainstorm designs, 
# clarify usage of sqlite, and help with debugging. After using this tool, I reviewed and edited the content as needed to 
# ensure its accuracy and take full responsibility for the content in relation to grading.
# Phillip Truong   (phillipt24)

import sqlite3
from datetime import date

def init_db(db_path='data/habit_tracker.db'):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            created DATE NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit_id INTEGER NOT NULL,
            entry_date DATE NOT NULL,
            completed INTEGER NOT NULL,
            FOREIGN KEY (habit_id) REFERENCES habits(id)
        )
    ''')
    conn.commit()
    conn.close()

def add_habit(name, db_path='data/habit_tracker.db'):
    created = date.today().isoformat()

    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    try:
        c.execute('INSERT INTO habits (name, created) VALUES (?, ?)', (name, created))
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    conn.close()

def list_habits(db_path='data/habit_tracker.db'):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT id, name, created FROM habits ORDER BY id')
    rows = c.fetchall()
    conn.close()
    return rows

def mark_completion(habit_id, entry_date=None, completed=1, db_path='data/habit_tracker.db'):
    if entry_date is None:
        entry_date = date.today().isoformat()
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    # Upsert entry for the date
    c.execute('SELECT id FROM entries WHERE habit_id = ? AND entry_date = ?', (habit_id, entry_date))
    r = c.fetchone()
    if r:
        c.execute('UPDATE entries SET completed = ? WHERE id = ?', (completed, r[0]))
    else:
        c.execute('INSERT INTO entries (habit_id, entry_date, completed) VALUES (?, ?, ?)', (habit_id, entry_date, completed))
    conn.commit()
    conn.close()

def get_entries_for_habit(habit_id, db_path='data/habit_tracker.db'):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT entry_date, completed FROM entries WHERE habit_id = ? ORDER BY entry_date', (habit_id,))
    rows = c.fetchall()
    conn.close()
    return rows

def get_completion_counts(habit_id, db_path='data/habit_tracker.db'):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM entries WHERE habit_id = ? AND completed = 1', (habit_id,))
    total = c.fetchone()[0]
    conn.close()
    return total