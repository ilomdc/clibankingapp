
# This file saves and loads banking data using JSON files

# Import tools for JSON files and folders
import json
import os


def make_data_folder():
    # Check if the data folder already exists
    if not os.path.exists("data"):

        # Create data folder if missing
        os.makedirs("data")


def load_users():
    # Make sure data folder exists
    make_data_folder()

    try:
        # Open users.json in read mode
        file = open("data/users.json", "r")

        # Convert JSON text into Python dictionary
        users = json.load(file)

        # Close file after reading
        file.close()

        # Return user data
        return users

    except FileNotFoundError:
        # If file does not exist yet, return empty dictionary
        return {}

    except json.JSONDecodeError:
        # If file is blank or damaged, return empty dictionary
        return {}


def save_users(user_data):
    # Make sure data folder exists
    make_data_folder()

    # Open users.json in write mode
    file = open("data/users.json", "w")

    # Save Python dictionary into JSON file
    json.dump(user_data, file, indent=4)

    # Close file after saving
    file.close()


def load_accounts():
    # Make sure data folder exists
    make_data_folder()

    try:
        # Open accounts.json in read mode
        file = open("data/accounts.json", "r")

        # Convert JSON into Python dictionary
        accounts = json.load(file)

        # Close file after reading
        file.close()

        # Return account data
        return accounts

    except FileNotFoundError:
        # If no accounts exist yet, return empty dictionary
        return {}

    except json.JSONDecodeError:
        # If file is blank or damaged
        return {}


def save_accounts(account_data):
    # Make sure data folder exists
    make_data_folder()

    # Open accounts.json in write mode
    file = open("data/accounts.json", "w")

    # Save dictionary into JSON file
    json.dump(account_data, file, indent=4)

    # Close file after saving
    file.close()


def load_transactions():
    # Make sure data folder exists
    make_data_folder()

    try:
        # Open transactions.json in read mode
        file = open("data/transactions.json", "r")

        # Convert JSON into Python list
        transaction_list = json.load(file)

        # Close file after reading
        file.close()

        # Return transaction list
        return transaction_list

    except FileNotFoundError:
        # If file does not exist yet, return empty list
        return []

    except json.JSONDecodeError:
        # If file is blank or damaged
        return []


def save_transactions(transaction_data):
    # Make sure data folder exists
    make_data_folder()

    # Open transactions.json in write mode
    file = open("data/transactions.json", "w")

    # Save transaction list into JSON file
    json.dump(transaction_data, file, indent=4)

    # Close file after saving
    file.close()


def load_id_counters():
    # Make sure data folder exists
    make_data_folder()

    try:
        # Open id_counters.json in read mode
        file = open("data/id_counters.json", "r")

        # Convert JSON into Python dictionary
        counters = json.load(file)

        # Close file after reading
        file.close()

        # Return counter data
        return counters

    except FileNotFoundError:
        # If file does not exist yet, start counters at zero
        return {
            "U": 0,   # User IDs
            "C": 0,   # Checking IDs
            "S": 0,   # Savings IDs
            "T": 0    # Transaction IDs
        }

    except json.JSONDecodeError:
        # If file is blank or damaged
        return {
            "U": 0,
            "C": 0,
            "S": 0,
            "T": 0
        }


def save_id_counters(counter_data):
    # Make sure data folder exists
    make_data_folder()

    # Open id_counters.json in write mode
    file = open("data/id_counters.json", "w")

    # Save counters into JSON file
    json.dump(counter_data, file, indent=4)

    # Close file after saving
    file.close()


def make_new_id(prefix):
    # Load current ID counters
    counters = load_id_counters()

    # If prefix does not exist, create it
    if prefix not in counters:
        counters[prefix] = 0

    # Increase selected counter by 1
    counters[prefix] = counters[prefix] + 1

    # Save updated counters
    save_id_counters(counters)

    # Create new ID like U0001 or C0001
    new_id = prefix + format(counters[prefix], "04d")

    # Return new ID
    return new_id