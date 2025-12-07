# I have neither given nor received unauthorized assistance on this assignment.
# During the preparation of this assignment, Phillip Truong used ChatGPT in Research and Debugging to Brainstorm designs, 
# clarify usage of sqlite, and help with debugging. After using this tool, I reviewed and edited the content as needed to 
# ensure its accuracy and take full responsibility for the content in relation to grading.
# Phillip Truong   (phillipt24)

# This python script is the command-line interface for the habit tracker.
# Shows the user a menu and calls database functions based on user choices.

from database import init_db, add_habit, list_habits, mark_completion, get_entries_for_habit, get_completion_counts
from visualizer import plot_habit
from datetime import date
import os

# Database file path
DB_PATH = os.path.join('data', 'habit_tracker.db')

def print_menu():
    # Print the main menu options
    print("\nHabit Tracker Menu")
    print("1 - Add a new habit")
    print("2 - List habits")
    print("3 - Mark completion for today")
    print("4 - Show habit history (text)")
    print("5 - Generate habit chart (PNG)")
    print("6 - Exit")

def choose_habit():
    # Prompt the user to select a habit from the list
    rows = list_habits(DB_PATH)
    if not rows:
        print('No habits yet. Add one first.')
        return None
    # Display all habits to the user
    for r in rows:
        print(f"{r[0]}: {r[1]} (created {r[2]})")
    # Ask user to type an ID
    try:
        hid = int(input('Enter habit id: ').strip())
        ids = [r[0] for r in rows]
        if hid in ids:
            return hid
    except ValueError:
        # User typed something that isn't an integer
        pass
    print('Invalid id.')
    return None

def main():
    # Makes sure the database exists and the tables are created
    init_db(DB_PATH)
    while True:
        print_menu()
        choice = input('Choice: ').strip()
        if choice == '1':
            # Add a habit
            name = input('Habit name: ').strip()
            add_habit(name, DB_PATH)
            print('Added habit (or already exists).')
        elif choice == '2':
            # List habits and total completions
            rows = list_habits(DB_PATH)
            if not rows:
                print('No habits yet.')
            for r in rows:
                total = get_completion_counts(r[0], DB_PATH)
                print(f"{r[0]}: {r[1]} - total completions: {total}")
        elif choice == '3':
            # Mark today's completion
            hid = choose_habit()
            if hid:
                mark_completion(hid, date.today().isoformat(), 1, DB_PATH)
                print('Marked as completed for today.')
        elif choice == '4':
            # Show history in text format
            hid = choose_habit()
            if hid:
                rows = get_entries_for_habit(hid, DB_PATH)
                if not rows:
                    print('No entries yet for that habit.')
                for e in rows:
                    print(f"{e[0]}: {'Yes' if e[1] == 1 else 'No'}")
        elif choice == '5':
            # Generate PNG chart
            hid = choose_habit()
            if hid:
                rows = list_habits(DB_PATH)
                name = next((r[1] for r in rows if r[0] == hid), f'Habit {hid}')
                out = os.path.join('docs', f'habit_{hid}_chart.png')
                plot_habit(hid, name, DB_PATH, save_path=out)
        elif choice == '6':
            print('Goodbye.')
            break
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()