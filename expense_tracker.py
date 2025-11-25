import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self, filename='expenses.json'):
        self.filename = filename
        self.expenses = self.load_expenses()
    
    def load_expenses(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    
    def save_expenses(self):
        with open(self.filename, 'w') as f:
            json.dump(self.expenses, f, indent=2)
    
    def add_expense(self, amount, description, category='Other'):
        expense = {
            'id': len(self.expenses) + 1,
            'amount': float(amount),
            'description': description,
            'category': category,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.expenses.append(expense)
        self.save_expenses()
        print(f"Added expense: ${amount} - {description}")
    
    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded.")
            return
        
        print("\n--- Expenses ---")
        total = 0
        for expense in self.expenses:
            print(f"{expense['id']}. ${expense['amount']:.2f} - {expense['description']} ({expense['category']}) - {expense['date']}")
            total += expense['amount']
        print(f"\nTotal: ${total:.2f}")
    
    def delete_expense(self, expense_id):
        self.expenses = [e for e in self.expenses if e['id'] != expense_id]
        self.save_expenses()
        print(f"Deleted expense {expense_id}")

def main():
    tracker = ExpenseTracker()
    
    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Delete expense")
        print("4. Exit")
        
        choice = input("Choose option: ")
        
        if choice == '1':
            amount = input("Amount: $")
            description = input("Description: ")
            category = input("Category (optional): ") or "Other"
            tracker.add_expense(amount, description, category)
        
        elif choice == '2':
            tracker.view_expenses()
        
        elif choice == '3':
            expense_id = int(input("Expense ID to delete: "))
            tracker.delete_expense(expense_id)
        
        elif choice == '4':
            break

if __name__ == "__main__":
    main()