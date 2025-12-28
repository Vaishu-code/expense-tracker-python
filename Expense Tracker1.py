
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


# ------------------ File Handling ------------------

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# ------------------ Add Expense ------------------

def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food, Transport, etc.): ")
        date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ")

        if date_input == "":
            date = datetime.now().strftime("%Y-%m-%d")
        else:
            date = date_input

        expense = {
            "amount": amount,
            "category": category,
            "date": date
        }

        expenses.append(expense)
        save_expenses(expenses)
        print("Expense added successfully!\n")

    except ValueError:
        print("Invalid amount! Please enter a number.\n")


# ------------------ View Summary ------------------

def view_summary(expenses):
    if not expenses:
        print("No expenses found.\n")
        return

    total = 0.0
    category_summary = {}

    for exp in expenses:
        if isinstance(exp, dict) and "amount" in exp and "category" in exp:
            try:
                amount = float(exp["amount"])  # Convert to float to handle string amounts
                total += amount
                category = exp["category"]
                category_summary[category] = category_summary.get(category, 0.0) + amount
            except ValueError:
                print(f"Warning: Invalid amount in expense: {exp}")
        else:
            print(f"Warning: Invalid expense entry: {exp}")

    print("\n--- Expense Summary ---")
    print(f"Total Spending: ₹{total:.2f}")

    print("\nCategory-wise Spending:")
    for cat, amt in category_summary.items():
        print(f"{cat}: ₹{amt:.2f}")
    print()


# ------------------ View Spending by Date ------------------

def view_by_date(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    found = False
    total = 0.0

    for exp in expenses:
        if exp["date"] == date:
            try:
                amount = float(exp["amount"])  # Convert to float to handle string amounts
                print(f"{exp['category']} - ₹{amount}")
                total += amount
                found = True
            except ValueError:
                print(f"Warning: Invalid amount in expense: {exp}")

    if found:
        print(f"Total on {date}: ₹{total}\n")
    else:
        print("No expenses found on this date.\n")


# ------------------ Main Menu ------------------

def main():
    expenses = load_expenses()

    while True:
        print("==== Personal Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. View Expenses by Date")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_summary(expenses)
        elif choice == "3":
            view_by_date(expenses)
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()