
# This file creates reports from transaction history

# Import csv tool for spreadsheet files
import csv

# Import transaction file
import transactions


def show_all_transactions(username):
    transactions.show_transactions(username)
    

def search_by_user(username):
    # Get transaction list
    records = transactions.transaction_history

    print("\n--- Search Results ---")

    # Track if something was found
    found = False

    # Check each transaction
    for item in records:

        # Compare usernames ignoring capital letters
        if item["user"].lower() == username.lower():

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

            found = True

    # If nothing matched
    if found == False:
        print("No records found.")


def search_by_transaction_id(username):
    # Ask user for transaction ID
    wanted_id = input("Enter Transaction ID (example T0001): ").upper()

    # Get transaction list
    records = transactions.transaction_history

    print("\n--- Transaction Search ---")

    found = False

    # Search every transaction
    for item in records:

        if item["transaction_id"] == wanted_id and item["user"] == username:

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

            found = True

    # If no match found
    if found == False:
        print("Transaction ID not found.")


def sort_by_amount(username):
    # Get transaction list
    records = transactions.transaction_history

    # Sort smallest to largest amount
    sorted_list = sorted(
        records,
        key=lambda item: item["amount"]
    )

    print("\n--- Sorted by Amount ---")

    # Show sorted records
    for item in sorted_list:
        if item["user"] == username:
            print(
                item["transaction_id"],
                "|",
                item["date"],
                "|",
                item["user"],
                "|",
                item["type"],
                "| $",
                format(item["amount"], ".2f")
            )

def sort_by_date(username):
    # Get transaction list
    records = transactions.transaction_history

    # Sort transactions by date
    sorted_list = sorted(
        records,
        key=lambda item: item["date"]
    )

    print("\n--- Sorted by Date ---")

    # Show sorted records
    for item in sorted_list:
        if item["user"] == username:
            print(
                item["transaction_id"],
                "|",
                item["date"],
                "|",
                item["user"],
                "|",
                item["type"],
                "| $",
                format(item["amount"], ".2f")
            )

def export_csv(username):
    # Get transaction list
    records = transactions.transaction_history

    # Open CSV file in write mode
    file = open("reports.csv", "w", newline="")

    # Create writer tool
    writer = csv.writer(file)

    # Add header row
    writer.writerow([
        "Transaction ID",
        "Date",
        "User ID",
        "Username",
        "Type",
        "Amount"
    ])

    # Add every transaction row
    for item in records:
        if item["user"] == username:
            writer.writerow([
                item["transaction_id"],
                item["date"],
                item["user_id"],
                item["user"],
                item["type"],
                item["amount"]
            ])

    # Close file
    file.close()

    print("CSV report created successfully.")