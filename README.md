# I have neither given nor received unauthorized assistance on this assignment.
# During the preparation of this assignment, Phillip Truong used ChatGPT in Research, the README file, and Debugging to Brainstorm designs, clarify usage of sqlite, and help with debugging. After using this tool, I reviewed and edited the content as needed to ensure its accuracy and take full responsibility for the content in relation to grading.
# Phillip Truong   (phillipt24)

# Personal Habit Tracker (SQLite + matplotlib)

## Overview
A simple command-line habit tracker that stores habits and daily completion entries in an SQLite database and can generate simple completion charts with matplotlib.

## Video Link
https://youtu.be/xUser5DocOM

## Repository structure
- code/ - source code (main.py, database.py, visualizer.py)
- data/ - SQLite database (created at runtime)
- tests/ - sample test inputs
- docs/ - generate charts and screenshots

## Requirements
- Python 3.8+
- matplotlib

Install dependencies:
pip install matplotlib python-docx

## How to run
From repository root:
python code/main.py

The program will create `data/habit_tracker.db` automatically.

## Features
- Add habit
- Mark completion for today
- List habits and counts
- Show textual history
- Generate a PNG chart for a habit (saved to docs/)