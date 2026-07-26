from login import login_menu, logout, get_current_user
from income import add_income, view_income, delete_income
from expense import add_expense, view_expense, get_balance, delete_expense
from search import search_transactions
from display import show_reports
from report import generate_report
from utils import confirm_delete


def print_main_menu(username):
    print(f"\nExpense Management System (logged in as {username})")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Income")
    print("4. View Expense")
    print("5. Check Balance")
    print("6. Search")
    print("7. Remove Transaction")
    print("8. Display Summary")
    print("9. Generate Report")
    print("10. Logout")
    print("11. Exit")


def handle_add_income():
    try:
        amount = float(input("Enter Amount: ").strip())
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    category = input("Category: ").strip()
    note = input("Note (optional): ").strip()

    try:
        entry = add_income(amount, category, note)
        print(
            f"Added income #{entry['id']} of {entry['amount']} "
            f"in category '{entry['category']}'"
        )
    except ValueError as e:
        print("Error:", e)


def handle_add_expense():
    try:
        amount = float(input("Enter Amount: ").strip())
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    category = input("Category: ").strip()
    note = input("Note (optional): ").strip()

    try:
        entry = add_expense(amount, category, note)
        print(
            f"Added expense #{entry['id']} of {entry['amount']} "
            f"in category '{entry['category']}'"
        )
    except ValueError as e:
        print("Error:", e)


def handle_view_income():
    entries = view_income()

    if not entries:
        print("No income entries recorded yet.")
        return

    for item in entries:
        print(
            f"{item['id']} | "
            f"{item['amount']} | "
            f"{item['category']} | "
            f"{item['date']} | "
            f"{item.get('note', '')}"
        )


def handle_view_expense():
    entries = view_expense()

    if not entries:
        print("No expense entries recorded yet.")
        return

    for item in entries:
        print(
            f"{item['id']} | "
            f"{item['amount']} | "
            f"{item['category']} | "
            f"{item['date']} | "
            f"{item.get('note', '')}"
        )


def handle_search():
    keyword = input("Search keyword: ").strip()
    search_transactions(keyword)


def _confirm_and_delete(trans_type, entry):
    print(
        f"\n{trans_type.capitalize():<10} | "
        f"{entry['amount']:<10} | "
        f"{entry['category']:<15} | "
        f"{entry['date']:<12} | "
        f"{entry.get('note', '')}"
    )

    if not confirm_delete():
        print("Cancelled — nothing was removed.")
        return

    if trans_type == "income":
        delete_income(entry["id"])
    else:
        delete_expense(entry["id"])
    print("Transaction removed successfully.")


def _remove_by_type_and_id():
    trans_type = input("Type (income/expense): ").strip().lower()
    if trans_type not in ("income", "expense"):
        print("Error: type must be 'income' or 'expense'.")
        return

    try:
        transaction_id = int(input("Enter the ID to remove: ").strip())
    except ValueError:
        print("Error: Please enter a valid numeric ID.")
        return

    entries = view_income() if trans_type == "income" else view_expense()
    match = next((item for item in entries if item["id"] == transaction_id), None)

    if match is None:
        print(f"No {trans_type} entry found with ID {transaction_id}.")
        return

    _confirm_and_delete(trans_type, match)


def _remove_from_search_results():
    results = search_transactions()
    if not results:
        return

    print("\nSelect the entry to remove:")
    for idx, item in enumerate(results, start=1):
        print(
            f"{idx}. [{item['type']}] ID {item['id']} | "
            f"{item['amount']} | {item['category']} | "
            f"{item['date']} | {item.get('note', '')}"
        )

    try:
        choice = int(input("\nEnter the number of the entry to remove (0 to cancel): ").strip())
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    if choice == 0:
        print("Cancelled.")
        return
    if choice < 1 or choice > len(results):
        print("Invalid selection.")
        return

    match = results[choice - 1]
    _confirm_and_delete(match["type"], match)


def handle_remove():
    print("\n--- Remove a Transaction ---")
    print("1. Remove by Type + ID")
    print("2. Search, then remove")
    method = input("Choose an option: ").strip()

    if method == "1":
        _remove_by_type_and_id()
    elif method == "2":
        _remove_from_search_results()
    else:
        print("Invalid option.")


def handle_logout():
    try:
        logout()
        return True
    except RuntimeError as e:
        print("Error:", e)
        return False


def main():
    username = login_menu()   # مهم جداً

    while True:
        print_main_menu(username)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_add_income()

        elif choice == "2":
            handle_add_expense()

        elif choice == "3":
            handle_view_income()

        elif choice == "4":
            handle_view_expense()

        elif choice == "5":
            print(f"Current balance: {get_balance()}")

        elif choice == "6":
            handle_search()

        elif choice == "7":
            handle_remove()

        elif choice == "8":
            show_reports()

        elif choice == "9":
            generate_report()

        elif choice == "10":
            if handle_logout():
                username = login_menu()

        elif choice == "11":
            print("Session terminated successfully. Have a great day!")
            break

        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()