# I have neither given nor received unauthorized assistance on this assignment.
# During the preparation of this assignment, Phillip Truong used ChatGPT in Research and Debugging to Brainstorm designs, 
# clarify usage of sqlite, and help with debugging. After using this tool, I reviewed and edited the content as needed to 
# ensure its accuracy and take full responsibility for the content in relation to grading.
# Phillip Truong   (phillipt24)

import matplotlib.pyplot as plt
import sqlite3
import os
from datetime import datetime

def plot_habit(habit_id, habit_name, db_path='data/habit_tracker.db', save_path=None):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT entry_date, completed FROM entries WHERE habit_id = ? ORDER BY entry_date', (habit_id,))
    rows = c.fetchall()
    conn.close()

    if not rows:
        print("No data to plot for ", habit_name)
        return

    dates = [datetime.fromisoformat(r[0]) for r in rows]
    values = [r[1] for r in rows]

    plt.figure(figsize=(8, 4))
    plt.plot(dates, values, marker='o')
    plt.title(f'Habit completion over time: {habit_name}')
    plt.xlabel('Date')
    plt.ylabel('Completed (1=yes, 0=no)')
    plt.ylim(-0.1, 1.1)
    plt.grid(True)
    plt.tight_layout()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path)
        print(f"Saved chart to", save_path)
    else:
        plt.show() 
    plt.close()