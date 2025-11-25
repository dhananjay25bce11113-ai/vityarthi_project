# Expense Tracker

A simple command-line expense tracker to manage your daily expenses.

## Features

- Add expenses with amount, description, and category
- View all expenses with total
- Delete expenses by ID
- Persistent storage in JSON format

## Usage

Run the tracker:
```bash
python expense_tracker.py
```

Follow the menu options:
1. Add expense - Enter amount, description, and optional category
2. View expenses - See all recorded expenses with total
3. Delete expense - Remove an expense by ID
4. Exit - Close the application

## Generate Statement

Create a monthly statement:
```bash
python statement.py
```

## Files

- `expense_tracker.py` - Main application
- `statement.py` - Generate expense statements
- `expenses.json` - Data storage (auto-created)
