import json
import os

DATABASE_FILE = "database.json"


#انشاء قاعده البيانات

def create_database():
    if not os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "w") as file:
            json.dump({
                "income": [],
                "expense": []
            }, file, indent=4)


# قراءة البيانات من الملف
def load_data():
    create_database()
    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


# حفظ البيانات في الملف
def save_data(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


# إنشاء ID جديد
def generate_id():
    data = load_data()

    all_transactions = data["income"] + data["expense"]

    if len(all_transactions) == 0:
        return 1

    return max(item["id"] for item in all_transactions) + 1


# إضافة عملية جديدة
def add_transaction(date, trans_type, category, amount, note):

    data = load_data()

    transaction = {
        "id": generate_id(),
        "date": date,
        "type": trans_type,
        "category": category,
        "amount": float(amount),
        "note": note
    }

    if trans_type.lower() == "income":
        data["income"].append(transaction)
    elif trans_type.lower() == "expense":
        data["expense"].append(transaction)
    else:
        print("Invalid Transaction Type")
        return

    save_data(data)


# عرض جميع العمليات
def get_transactions():
    data = load_data()
    return data["income"] + data["expense"]


# البحث عن عملية
def find_transaction(transaction_id):

    data = load_data()

    for transaction in data["income"] + data["expense"]:
        if transaction["id"] == transaction_id:
            return transaction

    return None


# تعديل عملية
def update_transaction(transaction_id, new_data):

    data = load_data()

    for section in ["income", "expense"]:
        for transaction in data[section]:

            if transaction["id"] == transaction_id:

                transaction.update(new_data)

                save_data(data)

                return True

    return False


# حذف عملية
def delete_transaction(transaction_id):

    data = load_data()

    for section in ["income", "expense"]:
        for transaction in data[section]:

            if transaction["id"] == transaction_id:

                data[section].remove(transaction)

                save_data(data)

                return True

    return False


# حساب عدد العمليات
def count_transactions():

    data = load_data()

    return len(data["income"]) + len(data["expense"])


# إنشاء قاعدة البيانات عند تشغيل الملف
create_database()