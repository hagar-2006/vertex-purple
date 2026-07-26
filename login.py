#login
import hashlib
from database import load_data, save_data

current_user = None

def _hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def register(username, password):
    if not username or not password:
        raise ValueError("Username and password cannot be empty")

    data = load_data()
    data.setdefault("users", [])

    for user in data["users"]:
        if user["username"] == username:
            raise ValueError(f"Username '{username}' already exists")

    data["users"].append({
        "username": username,
        "password": _hash_password(password)
    })

    save_data(data)
    return True
def login(username, password):
    global current_user

    data = load_data()
    users = data.get("users", [])
    hashed = _hash_password(password)
    for user in users:
        if user["username"] == username and user["password"] == hashed:
            current_user = username
            return True
    raise PermissionError("Invalid username or password")

def logout():
  global current_user
  if current_user is None:
      raise RuntimeError("No user is currently logged in")
  current_user = None

def get_current_user():
  return current_user

def is_logged_in():
  return current_user is not None

def login_menu():
  while not is_logged_in():
        print("\nWelcome to Expense Management System")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            try:
                login(username, password)
                print(f"Welcome back, {username}!")
            except PermissionError as e:
                print("Error:", e)

        elif choice == "2":
            username = input("Choose a username: ").strip()
            password = input("Choose a password: ").strip()
            try:
                register(username, password)
                print(f"Account created successfully for '{username}'")
            except ValueError as e:
                print("Error:", e)

        elif choice == "3":
            print("Session terminated successfully. Have a great day!")
            raise SystemExit
        else:
            print("Invalid option, try again")

  return current_user