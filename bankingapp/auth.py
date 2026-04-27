
# This file handles user registration and login

# Import storage file to load/save users
import storage

# Import hashlib for password hashing
import hashlib


def hash_password(password):
    # Convert password text into bytes
    password_bytes = password.encode()

    # Create SHA256 hash object
    hashed_value = hashlib.sha256(password_bytes)

    # Convert hash into readable text
    final_hash = hashed_value.hexdigest()

    # Return hashed password
    return final_hash


def register_user():
    # Load saved users from users.json
    users = storage.load_users()

    print("\n--- Register New User ---")

    # Ask for username
    username = input("Create username: ").strip()

    # Check if username is blank
    if username == "":
        print("Username cannot be empty.")
        return None

    # Check if username already exists
    if username in users:
        print("That username already exists.")
        return None

    # Ask for password
    password = input("Create password: ").strip()

    # Check if password is blank
    if password == "":
        print("Password cannot be empty.")
        return None

    # Generate new user ID like U0001
    user_id = storage.make_new_id("U")

    # Convert password into secure hash
    secure_password = hash_password(password)

    # Save new user into dictionary
    users[username] = {
        "user_id": user_id,
        "password": secure_password
    }

    # Save updated users dictionary
    storage.save_users(users)

    print("Account created successfully!")
    print("Your User ID is:", user_id)

    # Return username so main.py knows who logged in
    return username


def login_user():
    # Load saved users
    users = storage.load_users()

    print("\n--- Login ---")

    # Ask for username
    username = input("Username: ").strip()

    # Ask for password
    password = input("Password: ").strip()

    # Check if username exists
    if username not in users:
        print("Username was not found.")
        return None

    # Hash typed password for comparison
    secure_password = hash_password(password)

    # Compare stored password hash with typed password hash
    if users[username]["password"] == secure_password:
        print("Login successful!")
        print("Welcome,", username)
        print("User ID:", users[username]["user_id"])

        return username

    # If password does not match
    print("Wrong password.")
    return None