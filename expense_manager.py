expenses = []

def add_expense():
    description = input("Enter Description: ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))

    expense = {
        "description": description,
        "category": category,
        "amount": amount
    }
    expenses.append(expense)
    print("Expenditure added successfully")

def view_expense():
    if not expenses:
        print("No Expense Recorded")
        return

    print("\n==== Expense History ====")
    for i in range(len(expenses)):
        print(
            i + 1,
            expenses[i]["description"],
            expenses[i]["category"],
            "Rs.", expenses[i]["amount"]
        )