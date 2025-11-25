# Expense Tracker - Project Report

## Problem Statement
Managing personal finances is a common challenge for individuals who need to track their daily expenses. Without a systematic approach, it becomes difficult to understand spending patterns, control budgets, and make informed financial decisions. This project addresses the need for a simple, efficient command-line tool that allows users to record, categorize, view, and analyze their expenses with persistent data storage.

## Objectives
- Develop a user-friendly command-line expense tracking application
- Enable users to add, view, and delete expense records
- Implement persistent data storage using JSON format
- Provide expense categorization for better financial insights
- Generate comprehensive expense statements with category-wise breakdown
- Create a lightweight solution with minimal dependencies

## Functional Requirements

### FR1: Add Expense
- Users can add new expenses with amount, description, and optional category
- System automatically assigns unique ID and timestamp to each expense
- Data is immediately saved to persistent storage

### FR2: View Expenses
- Display all recorded expenses in a formatted list
- Show expense ID, amount, description, category, and date
- Calculate and display total sum of all expenses

### FR3: Delete Expense
- Users can remove expenses by specifying the expense ID
- System updates the data file after deletion

### FR4: Generate Statement
- Create expense summary grouped by category
- Calculate total amount and percentage for each category
- Export statement to text file for record-keeping

### FR5: Data Persistence
- Store all expenses in JSON format
- Automatically load existing data on application start
- Handle missing or corrupted data files gracefully

## Non-functional Requirements

### NFR1: Usability
- Simple menu-driven interface requiring no technical expertise
- Clear prompts and feedback messages
- Intuitive navigation through numbered options

### NFR2: Performance
- Instant response time for all operations
- Efficient file I/O operations
- Minimal memory footprint

### NFR3: Reliability
- Data integrity maintained across sessions
- Graceful error handling for invalid inputs
- Automatic file creation if data file doesn't exist

### NFR4: Maintainability
- Clean, modular code structure
- Well-defined class and method responsibilities
- Easy to extend with new features

### NFR5: Portability
- Cross-platform compatibility (Windows, macOS, Linux)
- Uses only Python standard library
- No external dependencies required

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────┐
│                     User Interface                       │
│                  (Command Line Menu)                     │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                Application Layer                         │
│  ┌──────────────────────┐  ┌─────────────────────────┐ │
│  │  ExpenseTracker      │  │  Statement Generator    │ │
│  │  - add_expense()     │  │  - generate_statement() │ │
│  │  - view_expenses()   │  │  - load_expenses()      │ │
│  │  - delete_expense()  │  │                         │ │
│  └──────────────────────┘  └─────────────────────────┘ │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  Data Layer                              │
│  ┌──────────────────────┐  ┌─────────────────────────┐ │
│  │  load_expenses()     │  │  save_expenses()        │ │
│  │  (Read JSON)         │  │  (Write JSON)           │ │
│  └──────────────────────┘  └─────────────────────────┘ │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Persistent Storage                          │
│              expenses.json                               │
└─────────────────────────────────────────────────────────┘
```

## Process Flow Diagram

```
                    START
                      │
                      ▼
              ┌───────────────┐
              │ Load Expenses │
              │  from JSON    │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Display Menu  │
              └───────┬───────┘
                      │
        ┌─────────────┼─────────────┬─────────────┐
        │             │             │             │
        ▼             ▼             ▼             ▼
   ┌────────┐   ┌─────────┐   ┌─────────┐   ┌──────┐
   │  Add   │   │  View   │   │ Delete  │   │ Exit │
   │Expense │   │Expenses │   │ Expense │   └──┬───┘
   └───┬────┘   └────┬────┘   └────┬────┘      │
       │             │              │           │
       ▼             ▼              ▼           ▼
   ┌────────┐   ┌─────────┐   ┌─────────┐   END
   │ Input  │   │ Display │   │ Input   │
   │ Data   │   │  List   │   │   ID    │
   └───┬────┘   └────┬────┘   └────┬────┘
       │             │              │
       ▼             │              ▼
   ┌────────┐       │          ┌─────────┐
   │ Save   │       │          │ Remove  │
   │  JSON  │       │          │ & Save  │
   └───┬────┘       │          └────┬────┘
       │             │              │
       └─────────────┴──────────────┘
                      │
                      ▼
              ┌───────────────┐
              │ Display Menu  │
              └───────────────┘
```

## UML Diagrams

### Use Case Diagram

```
                    ┌─────────────────────┐
                    │   Expense Tracker   │
                    │      System         │
                    └─────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
  ┌──────────┐        ┌──────────┐        ┌──────────┐
  │   Add    │        │   View   │        │  Delete  │
  │ Expense  │        │ Expenses │        │ Expense  │
  └──────────┘        └──────────┘        └──────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                        ┌────────┐
                        │  User  │
                        └────┬───┘
                             │
                             │
                        ┌────▼─────┐
                        │ Generate │
                        │Statement │
                        └──────────┘
```

### Class Diagram

```
┌─────────────────────────────────────────┐
│         ExpenseTracker                  │
├─────────────────────────────────────────┤
│ - filename: str                         │
│ - expenses: list                        │
├─────────────────────────────────────────┤
│ + __init__(filename: str)               │
│ + load_expenses(): list                 │
│ + save_expenses(): void                 │
│ + add_expense(amount, desc, cat): void  │
│ + view_expenses(): void                 │
│ + delete_expense(id: int): void         │
└─────────────────────────────────────────┘
                 │
                 │ uses
                 ▼
┌─────────────────────────────────────────┐
│            Expense (dict)               │
├─────────────────────────────────────────┤
│ + id: int                               │
│ + amount: float                         │
│ + description: str                      │
│ + category: str                         │
│ + date: str                             │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│       StatementGenerator                │
├─────────────────────────────────────────┤
│ + load_expenses(filename: str): list    │
│ + generate_statement(): void            │
└─────────────────────────────────────────┘
```

### Sequence Diagram - Add Expense

```
User          Main          ExpenseTracker       JSON File
 │              │                  │                 │
 │─Select Add──>│                  │                 │
 │              │                  │                 │
 │<─Input Amt───│                  │                 │
 │──Enter Amt──>│                  │                 │
 │              │                  │                 │
 │<─Input Desc──│                  │                 │
 │──Enter Desc─>│                  │                 │
 │              │                  │                 │
 │<─Input Cat───│                  │                 │
 │──Enter Cat──>│                  │                 │
 │              │                  │                 │
 │              │─add_expense()───>│                 │
 │              │                  │                 │
 │              │                  │─Create Expense──│
 │              │                  │                 │
 │              │                  │─save_expenses()>│
 │              │                  │                 │
 │              │                  │<────Write───────│
 │              │                  │                 │
 │              │<─Confirmation────│                 │
 │              │                  │                 │
 │<─Success Msg─│                  │                 │
 │              │                  │                 │
```

### Sequence Diagram - View Expenses

```
User          Main          ExpenseTracker       JSON File
 │              │                  │                 │
 │─Select View─>│                  │                 │
 │              │                  │                 │
 │              │─view_expenses()─>│                 │
 │              │                  │                 │
 │              │                  │─load_expenses()>│
 │              │                  │                 │
 │              │                  │<────Read────────│
 │              │                  │                 │
 │              │                  │─Format Display──│
 │              │                  │                 │
 │              │                  │─Calculate Total─│
 │              │                  │                 │
 │              │<─Expense List────│                 │
 │              │                  │                 │
 │<─Display─────│                  │                 │
 │              │                  │                 │
```

### Sequence Diagram - Generate Statement

```
User       statement.py    StatementGenerator    JSON File
 │              │                  │                 │
 │─Run Script──>│                  │                 │
 │              │                  │                 │
 │              │─generate_stmt()─>│                 │
 │              │                  │                 │
 │              │                  │─load_expenses()>│
 │              │                  │                 │
 │              │                  │<────Read────────│
 │              │                  │                 │
 │              │                  │─Group by Cat────│
 │              │                  │                 │
 │              │                  │─Calculate %─────│
 │              │                  │                 │
 │              │                  │─Print Report────│
 │              │                  │                 │
 │              │                  │─Save to TXT────>│
 │              │                  │                 │
 │              │<─Confirmation────│                 │
 │              │                  │                 │
 │<─Success Msg─│                  │                 │
 │              │                  │                 │
```

## Conclusion
This expense tracker provides a minimal yet complete solution for personal expense management. The modular architecture ensures maintainability, while the simple interface guarantees ease of use. The system successfully meets all functional and non-functional requirements with efficient data handling and clear user feedback.
