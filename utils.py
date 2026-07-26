#utils.py

def validate_amount(amount):
    """
    Check if amount is a valid positive number.
    """

    try:
        amount = float(amount)

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        return amount

    except ValueError:
        raise ValueError("Please enter numbers only.")


def validate_text(text, field_name="Field"):
    """
    Check if text is not empty.
    """

    if not text.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return text.strip()


def success(message):
    print("\n" + "=" * 40)
    print(message)
    print("=" * 40)


def error(message):
    print("\n" + "=" * 40)
    print("ERROR :", message)
    print("=" * 40)


def line():
    print("=" * 40)


def confirm_delete():
    answer = input("Delete this transaction? (y/n): ").lower()

    return answer == "y"
