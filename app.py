from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session

from login import login, register
from income import add_income, get_total_income, view_income, delete_income
from expense import add_expense, get_total_expense, view_expense, delete_expense

app = Flask(__name__)
app.secret_key = "vertex-dev-secret-key"  # change this before deploying for real users


def login_required(view_func):
    @wraps(view_func)
    def wrapped(*args, **kwargs):
        if not session.get("username"):
            return redirect(url_for("home"))
        return view_func(*args, **kwargs)
    return wrapped


def _filter_transactions(items, query):
    """
    Web-friendly search filter (kept here rather than in search.py,
    since search.py's search_transactions() reads from input() and
    print()s results — not usable directly inside a Flask route).
    Matches the same fields search.py checks: category, date, note.
    """
    if not query:
        return items

    q = query.strip().lower()
    return [
        item for item in items
        if q in str(item.get("category", "")).lower()
        or q in str(item.get("date", "")).lower()
        or q in str(item.get("note", "")).lower()
    ]


@app.route("/")
def home():
    if session.get("username"):
        return redirect(url_for("dashboard"))
    return render_template("vertex.html")


@app.route("/register", methods=["POST"])
def user_register():
    username = request.form.get("username")
    password = request.form.get("password")

    try:
        register(username, password)
        return render_template("vertex.html", success=f"Account created for '{username}'. You can log in now.")
    except Exception as e:
        return render_template("vertex.html", error=str(e))


@app.route("/login", methods=["POST"])
def user_login():
    username = request.form.get("username")
    password = request.form.get("password")

    try:
        login(username, password)
        session["username"] = username
        return redirect(url_for("dashboard"))
    except Exception as e:
        return render_template("vertex.html", error=str(e))


@app.route("/logout")
def user_logout():
    session.pop("username", None)
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required
def dashboard():
    total_income = get_total_income()
    total_expense = get_total_expense()
    balance = total_income - total_expense

    query = request.args.get("q", "").strip()
    incomes = _filter_transactions(view_income(), query)
    expenses = _filter_transactions(view_expense(), query)

    return render_template(
        "dashboard.html",
        username=session.get("username"),
        total_income=total_income,
        total_expense=total_expense,
        balance=balance,
        incomes=incomes,
        expenses=expenses,
        query=query
    )


@app.route("/report")
@login_required
def report_view():
    incomes = view_income()
    expenses = view_expense()
    total_income = get_total_income()
    total_expense = get_total_expense()
    balance = total_income - total_expense

    category_totals = {}
    highest_expense = None
    lowest_expense = None

    for item in expenses:
        category = item["category"]
        category_totals[category] = category_totals.get(category, 0) + item["amount"]

        if highest_expense is None or item["amount"] > highest_expense["amount"]:
            highest_expense = item
        if lowest_expense is None or item["amount"] < lowest_expense["amount"]:
            lowest_expense = item

    return render_template(
        "report.html",
        username=session.get("username"),
        total_income=total_income,
        total_expense=total_expense,
        balance=balance,
        income_count=len(incomes),
        expense_count=len(expenses),
        category_totals=category_totals,
        highest_expense=highest_expense,
        lowest_expense=lowest_expense,
    )


@app.route("/add_income", methods=["POST"])
@login_required
def add_income_route():
    try:
        add_income(
            amount=float(request.form.get("amount")),
            category=request.form.get("category"),
            note=request.form.get("note", "")
        )
    except Exception as e:
        return str(e)
    return redirect(url_for("dashboard"))


@app.route("/add_expense", methods=["POST"])
@login_required
def add_expense_route():
    try:
        add_expense(
            amount=float(request.form.get("amount")),
            category=request.form.get("category"),
            note=request.form.get("note", "")
        )
    except Exception as e:
        return str(e)
    return redirect(url_for("dashboard"))


@app.route("/remove/<string:trans_type>/<int:transaction_id>", methods=["POST"])
@login_required
def remove_transaction_route(trans_type, transaction_id):
    try:
        if trans_type == "income":
            delete_income(transaction_id)
        elif trans_type == "expense":
            delete_expense(transaction_id)
    except LookupError:
        pass  # already removed / not found — nothing to do

    query = request.form.get("q", "")
    if query:
        return redirect(url_for("dashboard", q=query))
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
