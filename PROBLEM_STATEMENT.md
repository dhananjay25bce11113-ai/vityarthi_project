# Problem Statement: Expense Tracker

## Overview
Build a command-line application to help users track and manage their daily expenses efficiently.

## Problem
Many individuals struggle to keep track of their spending habits and need a simple tool to:
- Record expenses as they occur
- Categorize spending for better financial awareness
- Review past expenses and calculate totals
- Generate reports to understand spending patterns

## Requirements

### Functional Requirements
1. **Add Expense**: Users should be able to add an expense with:
   - Amount (required)
   - Description (required)
   - Category (optional, defaults to "Other")
   - Automatic timestamp

2. **View Expenses**: Display all recorded expenses with:
   - Unique ID for each expense
   - All expense details (amount, description, category, date)
   - Total sum of all expenses

3. **Delete Expense**: Remove an expense by its ID

4. **Generate Statement**: Create a summary report showing:
   - Expenses grouped by category
   - Total amount per category
   - Percentage distribution
   - Overall total

### Technical Requirements
- Data must persist between sessions
- Use JSON format for data storage
- Command-line interface for user interaction
- Handle missing data files gracefully

## Expected Output
- Interactive menu-driven interface
- Clear feedback for all operations
- Formatted expense listings
- Exportable statement reports

## Constraints
- No external database required
- Minimal dependencies (standard library only)
- Simple and intuitive user experience
