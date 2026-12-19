from expense_manager import (
    add_expense,
    view_expense,
    view_balance,
    set_starting_balance,
    add_balance,
)


def main():
    while True:
        print("\n===== College Expense Analyzer =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. View account balance")
        print("4. Set starting balance")
        print("5. Add money to balance")
        print("6. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expense()
        elif choice == "3":
            view_balance()
        elif choice == "4":
            set_starting_balance()
        elif choice == "5":
            add_balance()
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()