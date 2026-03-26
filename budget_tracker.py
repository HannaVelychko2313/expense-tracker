import csv
import os

# --- Constants ---
EXPENSE_FILE = "expenses.csv"
SETTINGS_FILE = "settings.txt"
expense_list = []

class Expense:
    def __init__(self, amount, category, description):
        self.amount = amount
        self.category = category
        self.description = description


def save_data(limit):
    # Save Expenses to CSV
    with open(EXPENSE_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Amount', 'Category', 'Description'])
        for exp in expense_list:
            writer.writerow([exp.amount, exp.category, exp.description])
    
    # Save Limit to TXT
    with open(SETTINGS_FILE, "w") as f:
        f.write(str(limit))
    print(f"\n💾 Data successfully saved.")

def load_expenses():
    if not os.path.exists(EXPENSE_FILE):
        return []
    loaded_list = []
    with open(EXPENSE_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            loaded_list.append(Expense(float(row['Amount']), row['Category'], row['Description']))
    return loaded_list

def load_limit():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as f:
            try: return float(f.read())
            except ValueError: return 0.0
    return 0.0


def get_valid_float(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val < 0: continue
            return val
        except ValueError:
            print("⚠️ Invalid number.")

def add_expense():
    while True:
        amount = get_valid_float('Amount: ')
        category = input('Category: ').strip().lower()
        description = input('Description: ')
        expense_list.append(Expense(amount, category, description))
        if input('Add another? y/n: ').lower() != 'y': break

def view_summary(limit):
    print('\n--- SUMMARY ---')
    if not expense_list:
        print("📭 No expenses recorded yet. Start adding some!")
        return 
    total = sum(exp.amount for exp in expense_list)
    print(f"Total Spent: ${total:.2f}")
    if limit > 0:
        status = f"Over by ${total-limit:.2f}" if total > limit else f"${limit-total:.2f} left"
        print(f"Budget: ${limit:.2f} ({status})")
    
   
    cats = {}
    for exp in expense_list:
        cats[exp.category] = cats.get(exp.category, 0) + exp.amount
    for c, a in cats.items():
        print(f" - {c:<15}: ${a:>8.2f}") 
   

def main():
    global expense_list
    print("####################### EXPENSE TRACKER 2026 #######################")
    
    expense_list = load_expenses()
    limit = load_limit()

    while True:
        print("\n1. Add expenses| 2. Get Summary | 3. Set Budget Limit | 4. Exit")
        choice = input("Please make your choice: ")
        
        match choice:
            case "1":
                add_expense()
            case "2":
                view_summary(limit)
            case "3":
                limit = get_valid_float("New Limit: ")
                save_data(limit) 
            case "4":
                save_data(limit)
                print("Goodbye!")
                break
            case _:
                print("Invalid choice.")

if __name__ == "__main__":
    main()