import csv
import os
from datetime import datetime

EXPENSES_FILE = 'expenses.csv'

class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.budget = None
        self.load_expenses()

    def add_expense(self):
        try:
            date_str = input('Enter date (YYYY-MM-DD): ')
            datetime.strptime(date_str, '%Y-%m-%d')
            category = input('Enter category (e.g., Food, Travel): ')
            amount = float(input('Enter amount: '))
            description = input('Enter description: ')
            expense = {
                'date': date_str,
                'category': category,
                'amount': amount,
                'description': description
            }
            self.expenses.append(expense)
            print('Expense added successfully!')
        except Exception as e:
            print(f'Error adding expense: {e}')

    def view_expenses(self):
        if not self.expenses:
            print('No expenses recorded.')
            return
        print('\nExpenses:')
        for exp in self.expenses:
            if all(k in exp and exp[k] for k in ['date', 'category', 'amount', 'description']):
                print(f"{exp['date']} | {exp['category']} | {exp['amount']} | {exp['description']}")
            else:
                print('Incomplete expense entry skipped.')

    def set_budget(self):
        try:
            self.budget = float(input('Enter monthly budget amount: '))
            print(f'Monthly budget set to {self.budget}')
        except Exception as e:
            print(f'Error setting budget: {e}')

    def track_budget(self):
        if self.budget is None:
            print('No budget set. Please set a budget first.')
            return
        total = sum(exp['amount'] for exp in self.expenses if 'amount' in exp)
        print(f'Total expenses: {total}')
        if total > self.budget:
            print('You have exceeded your budget!')
        else:
            print(f'You have {self.budget - total} left for the month.')

    def save_expenses(self):
        try:
            with open(EXPENSES_FILE, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['date', 'category', 'amount', 'description'])
                writer.writeheader()
                for exp in self.expenses:
                    writer.writerow(exp)
            print('Expenses saved successfully!')
        except Exception as e:
            print(f'Error saving expenses: {e}')

    def load_expenses(self):
        if not os.path.exists(EXPENSES_FILE):
            return
        try:
            with open(EXPENSES_FILE, 'r') as f:
                reader = csv.DictReader(f)
                self.expenses = []
                for row in reader:
                    try:
                        row['amount'] = float(row['amount'])
                        self.expenses.append(row)
                    except:
                        continue
            print('Expenses loaded.')
        except Exception as e:
            print(f'Error loading expenses: {e}')

    def menu(self):
        while True:
            print('\n--- Personal Expense Tracker ---')
            print('1. Add expense')
            print('2. View expenses')
            print('3. Track budget')
            print('4. Save expenses')
            print('5. Exit')
            choice = input('Choose an option (1-5): ')
            if choice == '1':
                self.add_expense()
            elif choice == '2':
                self.view_expenses()
            elif choice == '3':
                if self.budget is None:
                    self.set_budget()
                self.track_budget()
            elif choice == '4':
                self.save_expenses()
            elif choice == '5':
                self.save_expenses()
                print('Goodbye!')
                break
            else:
                print('Invalid choice. Please try again.')

if __name__ == '__main__':
    tracker = ExpenseTracker()
    tracker.menu()
