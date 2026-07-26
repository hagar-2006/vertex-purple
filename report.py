from database import load_data


def _get_all_transactions(data):
    """
    Builds one unified list of transactions from the separate
    income and expense lists, tagging each with its type.
    """
    transactions = []

    for item in data.get("income", []):
        t = dict(item)
        t["type"] = "income"
        transactions.append(t)

    for item in data.get("expense", []):
        t = dict(item)
        t["type"] = "expense"
        transactions.append(t)

    return transactions


def generate_report():
    """
    Generate a financial report from database transactions.
    """

    data = load_data()
    transactions = _get_all_transactions(data)

    if not transactions:
        print("\nNo transactions found.")
        return

    total_income = 0
    total_expense = 0
    category_report = {}

    highest_expense = None
    lowest_expense = None

    income_count = 0
    expense_count = 0

    for transaction in transactions:

        if transaction["type"] == "income":
            total_income += transaction["amount"]
            income_count += 1

        elif transaction["type"] == "expense":

            total_expense += transaction["amount"]
            expense_count += 1

            category = transaction["category"]

            if category not in category_report:
                category_report[category] = 0

            category_report[category] += transaction["amount"]

            if highest_expense is None or transaction["amount"] > highest_expense["amount"]:
                highest_expense = transaction

            if lowest_expense is None or transaction["amount"] < lowest_expense["amount"]:
                lowest_expense = transaction

    balance = total_income - total_expense

    print("\n" + "=" * 40)
    print("        FINANCIAL REPORT")
    print("=" * 40)

    print(f"Total Income   : {total_income}")
    print(f"Total Expense  : {total_expense}")
    print(f"Balance        : {balance}")

    print("-" * 40)

    print(f"Income Transactions : {income_count}")
    print(f"Expense Transactions: {expense_count}")

    print("-" * 40)

    print("Expenses By Category")

    for category, total in category_report.items():
        print(f"{category:<15} : {total}")

    print("-" * 40)

    if highest_expense:
        print("Highest Expense")
        print(
            f"{highest_expense['category']} - "
            f"{highest_expense['amount']} "
            f"({highest_expense.get('note', '')})"
        )

    print("-" * 40)

    if lowest_expense:
        print("Lowest Expense")
        print(
            f"{lowest_expense['category']} - "
            f"{lowest_expense['amount']} "
            f"({lowest_expense.get('note', '')})"
        )

    print("=" * 40)
