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


def show_reports():
    data = load_data()
    transactions = _get_all_transactions(data)

    if not transactions:
        print("\nNot enough data to generate reports.")
        return

    # Total Income, Expense, and Balance
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense

    # Separate transactions by type
    income_list = [t for t in transactions if t["type"] == "income"]
    expense_list = [t for t in transactions if t["type"] == "expense"]

    print("\n==========================================")
    print("        FINANCIAL SUMMARY REPORT          ")
    print("==========================================")
    print(f"Total Income  : ${total_income}")
    print(f"Total Expense : ${total_expense}")
    print(f"Balance       : ${balance}")
    print(f"Transactions  : Income ({len(income_list)}) | Expense ({len(expense_list)})")
    print("------------------------------------------")

    # Highest and Lowest Expense
    if expense_list:
        highest_exp = max(expense_list, key=lambda x: x["amount"])
        lowest_exp = min(expense_list, key=lambda x: x["amount"])
        print(f"Highest Expense: {highest_exp.get('note', '')} (${highest_exp['amount']}) - [{highest_exp['category']}]")
        print(f"Lowest Expense : {lowest_exp.get('note', '')} (${lowest_exp['amount']}) - [{lowest_exp['category']}]")
        print("------------------------------------------")

    # Expenses Breakdown by Category
    print("Expenses by Category:")
    category_totals = {}
    for t in expense_list:
        cat = t["category"]
        category_totals[cat] = category_totals.get(cat, 0) + t["amount"]

    for cat, total in category_totals.items():
        print(f"   - {cat:<15}: ${total}")

    print("==========================================\n")
