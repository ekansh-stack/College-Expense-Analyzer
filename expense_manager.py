import csv
import os

EXPENSES_FILE = "expenses.csv"
ACCOUNT_FILE = "account.csv"


def init_files():
    if not os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["description", "category", "amount"])

    if not os.path.exists(ACCOUNT_FILE):
        with open(ACCOUNT_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["starting_balance"])
            writer.writerow([0.0])


def load_expenses():
    init_files()
    expenses = []
    with open(EXPENSES_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "description": row["description"],
                "category": row["category"],
                "amount": float(row["amount"]),
            })
    return expenses


def get_starting_balance():
    init_files()
    with open(ACCOUNT_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            return float(row["starting_balance"])
    return 0.0


def set_starting_balance():
    init_files()
    balance = float(input("Enter starting/total account balance (Rs.): "))
    with open(ACCOUNT_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["starting_balance"])
        writer.writerow([balance])
    print("Account balance updated to Rs.", f"{balance:.2f}")


def add_expense():
    init_files()
    description = input("Enter Description: ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))

    with open(EXPENSES_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([description, category, amount])

    print("Expenditure added successfully")
    remaining = get_starting_balance() - sum(e["amount"] for e in load_expenses())
    print("Amount left in account: Rs.", f"{remaining:.2f}")


def view_expense():
    expenses = load_expenses()
    if not expenses:
        print("No Expense Recorded")
        return

    print("\n==== Expense History ====")
    for i in range(len(expenses)):
        print(
            i + 1,
            expenses[i]["description"],
            expenses[i]["category"],
            "Rs.", f"{expenses[i]['amount']:.2f}"
        )


def add_balance():
    init_files()
    amount = float(input("Enter Amount to Add (Rs.): "))
    new_balance = get_starting_balance() + amount

    with open(ACCOUNT_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["starting_balance"])
        writer.writerow([new_balance])

    print("Balance Updated Successfully")
    remaining = new_balance - sum(e["amount"] for e in load_expenses())
    print("Amount left in account: Rs.", f"{remaining:.2f}")

def view_balance():
    starting_balance = get_starting_balance()
    expenses = load_expenses()
    total_spent = sum(e["amount"] for e in expenses)
    amount_left = starting_balance - total_spent

    print("\n==== Account Summary ====")
    print("Starting Balance: Rs.", f"{starting_balance:.2f}")
    print("Total Spent:      Rs.", f"{total_spent:.2f}")
    print("Amount Left:      Rs.", f"{amount_left:.2f}")