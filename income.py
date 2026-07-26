#income
from datetime import datetime
from database import load_data, save_data

def _generate_id(items):
    if not items:
        return 1
    return max(item["id"] for item in items) + 1

def add_income(amount, category, note=""):
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")
    if not category or not category.strip():
        raise ValueError("Category cannot be empty")

    data = load_data()
    data.setdefault("income", [])

    new_entry = {
        "id": _generate_id(data["income"]),
        "amount": float(amount),
        "category": category.strip(),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "note": note
    }

    data["income"].append(new_entry)
    save_data(data)
    return new_entry

def view_income():
    data = load_data()
    return data.get("income", [])

def get_total_income(data=None):
    if data is None:
        data = load_data()
    return sum(item["amount"] for item in data.get("income", []))

def update_income(income_id, amount=None, category=None, note=None):
    data = load_data()
    income_list = data.get("income", [])

    for item in income_list:
        if item["id"] == income_id:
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

    raise LookupError(f"Income entry #{income_id} not found")

def delete_income(income_id):
    data = load_data()
    income_list = data.get("income", [])

    for item in income_list:
        if item["id"] == income_id:
            income_list.remove(item)
            data["income"] = income_list
            save_data(data)
            return True

    raise LookupError(f"Income entry #{income_id} not found")