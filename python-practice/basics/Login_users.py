
import json
import os
import hashlib
import secrets


DATABASE = "users.json"


# ---------------- DATABASE ----------------

def load_users():
    if not os.path.exists(DATABASE):
        return []

    with open(DATABASE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)


# ---------------- PASSWORD SECURITY ----------------

def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    )

    return hashed.hex(), salt


def verify_password(password, saved_hash, salt):

    hashed, _ = hash_password(password, salt)

    return secrets.compare_digest(hashed, saved_hash)


# ---------------- REGISTER ----------------

def register():

    print("\n========== CREATE ACCOUNT ==========")

    users = load_users()

    username = input("Enter username: ").strip()
    email = input("Enter email: ").strip().lower()
    password = input("Enter password: ")

    if not username or not email or not password:
        print("All fields are required!")
        return

    if any(user["username"].lower() == username.lower()
           for user in users):
        print("Username already exists!")
        return

    if any(user["email"] == email for user in users):
        print("Email already registered!")
        return

    if len(password) < 8:
        print("Password must contain at least 8 characters!")
        return

    if not any(char.isdigit() for char in password):
        print("Password must contain at least one number!")
        return

    password_hash, salt = hash_password(password)

    new_user = {
        "username": username,
        "email": email,
        "password": password_hash,
        "salt": salt
    }

    users.append(new_user)

    save_users(users)

    print("\nAccount created successfully!")
    print(f"Welcome, {username}!")


# ---------------- LOGIN ----------------

def login():

    print("\n========== USER LOGIN ==========")

    users = load_users()

    username = input("Username: ").strip()
    password = input("Password: ")

    for user in users:

        if user["username"].lower() == username.lower():

            if verify_password(
                password,
                user["password"],
                user["salt"]
            ):

                print("\nLogin successful!")
                print(f"Welcome back, {user['username']}!")

                user_dashboard(user)
                return

            else:
                print("Incorrect password!")
                return

    print("User not found!")


# ---------------- DASHBOARD ----------------

def user_dashboard(user):

    while True:

        print("\n========== USER DASHBOARD ==========")

        print(f"Logged in as: {user['username']}")

        print("1. View Profile")
        print("2. Change Password")
        print("3. Logout")

        choice = input("\nSelect option: ")

        if choice == "1":

            print("\n--- PROFILE INFORMATION ---")
            print("Username:", user["username"])
            print("Email:", user["email"])

        elif choice == "2":

            change_password(user)

        elif choice == "3":

            print("Logged out successfully!")
            break

        else:

            print("Invalid option!")


# ---------------- CHANGE PASSWORD ----------------

def change_password(user):

    users = load_users()

    current_password = input("Current password: ")

    if not verify_password(
        current_password,
        user["password"],
        user["salt"]
    ):

        print("Current password is incorrect!")
        return

    new_password = input("New password: ")

    if len(new_password) < 8 or not any(
        char.isdigit() for char in new_password
    ):

        print("Password must have at least 8 characters and one number!")
        return

    password_hash, salt = hash_password(new_password)

    for account in users:

        if account["username"].lower() == user["username"].lower():

            account["password"] = password_hash
            account["salt"] = salt

            user["password"] = password_hash
            user["salt"] = salt

            break

    save_users(users)

    print("Password changed successfully!")


# ---------------- MAIN APPLICATION ----------------

def main():

    while True:

        print("\n" + "=" * 40)
        print("       PYTHON AUTHENTICATION SYSTEM")
        print("=" * 40)

        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":

            register()

        elif choice == "2":

            login()

        elif choice == "3":

            print("\nThank you for using our system!")
            break

        else:

            print("\nInvalid selection! Try again.")


if __name__ == "__main__":
    main()
