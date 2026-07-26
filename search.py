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


def search_transactions(query=None):
    data = load_data()
    transactions = _get_all_transactions(data)

    if not transactions:
        print("\nNo transactions available to search.")
        return

    if query is None:
        query = input("\nEnter search term (Category, Date, Note, or Type): ").strip()
    query = query.strip().lower()

    results = []
    for t in transactions:
        if (query in str(t.get("category", "")).lower() or
            query in str(t.get("date", "")).lower() or
            query in str(t.get("note", "")).lower() or
            query in str(t.get("type", "")).lower()):
            results.append(t)

    if not results:
        print(f"\nNo results found matching '{query}'.")
        return results

    print(f"\n--- Search Results for: '{query}' ---")
    print(f"{'ID':<5} | {'Type':<10} | {'Amount':<10} | {'Category':<15} | {'Date':<12} | {'Notes'}")
    print("-" * 70)
    for t in results:
        print(f"{t.get('id', ''):<5} | {t.get('type', ''):<10} | {t.get('amount', 0):<10} | {t.get('category', ''):<15} | {t.get('date', ''):<12} | {t.get('note', '')}")

    return results
