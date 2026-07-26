#expense
from datetime import datetime
from database import load_data, save_data

def _generate_id(items):
    if not items:
        return 1
    return max(item["id"] for item in items) + 1


def add_expense(amount, category, note=""):
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    if not category or not category.strip():
        raise ValueError("Category cannot be empty")

    data = load_data()
    data.setdefault("expense", [])

    new_entry = {
        "id": _generate_id(data["expense"]),
        "amount": float(amount),
        "category": category.strip(),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "note": note
    }

    data["expense"].append(new_entry)
    save_data(data)
    return new_entry


def view_expense():
    data = load_data()
    return data.get("expense", [])


def get_total_expense(data=None):
    if data is None:
        data = load_data()
    return sum(item["amount"] for item in data.get("expense", []))


def update_expense(expense_id, amount=None, category=None, note=None):
    data = load_data()
    expense_list = data.get("expense", [])

    for item in expense_list:
        if item["id"] == expense_id:
            if amount is not None:
                if amount <= 0:
                    raise ValueError("Amount must be greater than zero")
                item["amount"] = float(amount)
            if category is not None:
                item["category"] = category
            if note is not None:
                item["note"] = note

            save_data(data)
            return item

    raise LookupError(f"Expense entry #{expense_id} not found")


def delete_expense(expense_id):
    data = load_data()
    expense_list = data.get("expense", [])

    for item in expense_list:
        if item["id"] == expense_id:
            expense_list.remove(item)
            data["expense"] = expense_list
            save_data(data)
            return True

    raise LookupError(f"Expense entry #{expense_id} not found")


def get_balance():
    from income import get_total_income
    data = load_data()
    return get_total_income(data) - get_total_expense(data)