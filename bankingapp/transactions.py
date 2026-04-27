
# This file handles deposits, withdrawals, transfers,
# and saves transaction history

# Import date/time tool
import datetime

# Import storage file
import storage


# Load saved transactions when program starts
transaction_history = storage.load_transactions()


def save_transaction(username, action_type, amount):
    # Load users so we can find user ID
    users = storage.load_users()

    # Check if username exists
    if username in users:
        user_id = users[username]["user_id"]
    else:
        user_id = "Unknown"

    # Create new transaction ID like T0001
    transaction_id = storage.make_new_id("T")

    # Get current date and time
    current_time = datetime.datetime.now()

    # Create one transaction dictionary
    new_record = {
        "transaction_id": transaction_id,
        "user": username,
        "user_id": user_id,
        "type": action_type,
        "amount": amount,
        "date": str(current_time)
    }

    # Add transaction to history list
    transaction_history.append(new_record)

    # Save updated list into transactions.json
    storage.save_transactions(transaction_history)


def deposit_money(account, username, amount):
    # Add money into selected account
    account.deposit(amount)

    # Save transaction record
    save_transaction(username, "Deposit", amount)


def withdraw_money(account, username, amount):
    # Try to remove money from account
    success = account.withdraw(amount)

    # Only save if withdrawal worked
    if success:
        save_transaction(username, "Withdraw", amount)


def transfer_money(sender_account, receiver_account, username, amount):
    # Try to remove money from sender account
    success = sender_account.withdraw(amount)

    if success:
        # Add money into receiver account
        receiver_account.deposit(amount)

        # Save transfer record
        save_transaction(username, "Transfer", amount)

        print("Transfer has been completed.")
    else:
        print("Transfer has failed.")


def show_transactions(username):
    # Display all saved transactions
    print("\n--- Transaction History ---")

    # Check if there are no transactions
    if len(transaction_history) == 0:
        print("No transactions found.")
        return

    # Loop through each transaction
    for item in transaction_history:
        if item["user"] == username:
            print(
                item["transaction_id"],
                "|",
                item["date"],
                "|",
                item["user_id"],
                "|",
                item["user"],
                "|",
                item["type"],
                "| $",
                format(item["amount"], ".2f")
            )