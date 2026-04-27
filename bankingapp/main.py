
# Main file that runs the CLI Banking App

import auth
import accounts
import transactions
import reports
import plotting
import utils
import storage


def main_menu():
    # Display menu before user logs in
    print("\n==============================")
    print("      CLI BANKING APP")
    print("==============================")
    print("1 -> Register New User")
    print("2 -> Login")
    print("3 -> Exit Program")
    print("==============================")


def banking_menu(current_user):
    # Display menu after user logs in
    print("\n==============================")
    print("        BANKING MENU")
    print("==============================")
    print("Logged in as:", current_user)
    print("------------------------------")
    print("1 -> Create Bank Account")
    print("2 -> View My Bank Accounts")
    print("3 -> Deposit Money")
    print("4 -> Withdraw Money")
    print("5 -> Transfer Money Between Accounts")
    print("6 -> View Transaction History")
    print("7 -> Search Transaction by ID")
    print("8 -> Sort Transactions by Amount")
    print("9 -> Sort Transactions by Date")
    print("10 -> Export Transactions to CSV")
    print("11 -> Savings Interest Calculator")
    print("12 -> Show Transaction Graph")
    print("13 -> Logout")
    print("==============================")


def choose_account_type():
    # Ask user what kind of bank account to create
    print("\n--- Choose Account Type ---")
    print("1 -> Checking Account")
    print("2 -> Savings Account")

    choice = utils.ask_menu_option(
        "Enter 1 or 2: ",
        ["1", "2"]
    )

    if choice == "1":
        return "checking"
    else:
        return "savings"


def create_bank_account(username):
    # Load all saved accounts
    saved_accounts = storage.load_accounts()

    # If user has no account list yet, create one
    if username not in saved_accounts:
        saved_accounts[username] = []

    # Ask if account is checking or savings
    account_type = choose_account_type()

    # Create account ID based on type
    if account_type == "checking":
        account_id = storage.make_new_id("C")
        new_account_object = accounts.CheckingAccount(account_id, username, 0)
    else:
        account_id = storage.make_new_id("S")
        new_account_object = accounts.SavingsAccount(account_id, username, 0)

    # Create dictionary to save
    new_account = {
        "account_id": account_id,
        "account_type": account_type,
        "balance": new_account_object.balance
    }

    # Add account to user list
    saved_accounts[username].append(new_account)

    # Save accounts file
    storage.save_accounts(saved_accounts)

    print("Bank account created successfully!")
    print("New Account ID:", account_id)


def get_user_accounts(username):
    # Load all accounts
    saved_accounts = storage.load_accounts()

    # If no accounts, return empty list
    if username not in saved_accounts:
        return []

    return saved_accounts[username]


def show_user_accounts(username):
    # Get user's accounts
    user_accounts = get_user_accounts(username)

    print("\n--- My Bank Accounts ---")

    if len(user_accounts) == 0:
        print("You do not have any bank accounts yet.")
        return

    # Show each account
    for index in range(len(user_accounts)):
        account = user_accounts[index]

        print("\nAccount Number:", index + 1)
        print("Account ID:", account["account_id"])
        print("Account Type:", account["account_type"])
        print("Balance: $", format(account["balance"], ".2f"))


def choose_saved_account(username):
    # Get saved accounts
    user_accounts = get_user_accounts(username)

    if len(user_accounts) == 0:
        print("Please create a bank account first.")
        return None

    # Show accounts
    show_user_accounts(username)

    # Create valid menu choices
    valid_choices = []

    for number in range(1, len(user_accounts) + 1):
        valid_choices.append(str(number))

    # Ask user which account to use
    choice = utils.ask_menu_option(
        "Choose account number: ",
        valid_choices
    )

    # Convert to list position
    account_index = int(choice) - 1

    selected_account = user_accounts[account_index]

    # Recreate account object
    if selected_account["account_type"] == "savings":
        account_object = accounts.SavingsAccount(
            selected_account["account_id"],
            username,
            selected_account["balance"]
        )
    else:
        account_object = accounts.CheckingAccount(
            selected_account["account_id"],
            username,
            selected_account["balance"]
        )

    return account_object


def save_selected_account(username, account_object):
    # Load accounts
    saved_accounts = storage.load_accounts()

    # Get this user's accounts
    user_accounts = saved_accounts[username]

    # Find matching account ID
    for index in range(len(user_accounts)):

        if user_accounts[index]["account_id"] == account_object.account_id:

            # Check account type
            if isinstance(account_object, accounts.SavingsAccount):
                account_type = "savings"
            else:
                account_type = "checking"

            # Update account info
            user_accounts[index] = {
                "account_id": account_object.account_id,
                "account_type": account_type,
                "balance": account_object.balance
            }

    # Save updated file
    storage.save_accounts(saved_accounts)


def transfer_between_accounts(username):
    # Get user accounts
    user_accounts = get_user_accounts(username)

    # Need two accounts minimum
    if len(user_accounts) < 2:
        print("You need at least two accounts to transfer money.")
        return

    print("\n--- Choose Account to Transfer FROM ---")
    sender_account = choose_saved_account(username)

    if sender_account is None:
        return

    print("\n--- Choose Account to Transfer TO ---")
    receiver_account = choose_saved_account(username)

    if receiver_account is None:
        return

    # Stop same account transfer
    if sender_account.account_id == receiver_account.account_id:
        print("You cannot transfer money to the same account.")
        return

    amount = utils.ask_for_money("Enter transfer amount: ")

    # Run transfer
    transactions.transfer_money(
        sender_account,
        receiver_account,
        username,
        amount
    )

    # Save both accounts
    save_selected_account(username, sender_account)
    save_selected_account(username, receiver_account)

def interest_calculator():
    # Interest calculator for savings accounts
    print("\n--- Savings Interest Calculator ---")
    print("Savings accounts earn 3 percent interest every month.")

    # Ask user for starting amount
    start_amount = utils.ask_for_money("Enter starting amount: ")

    # Ask user for number of months
    while True:
        try:
            months = int(input("Enter number of months: "))

            if months < 0:
                print("Months cannot be negative.")
            else:
                break

        except ValueError:
            print("Please enter a whole number.")

    # Use recursive function from accounts.py
    final_amount = accounts.calculate_interest_recursively(
        start_amount,
        months
    )

    # Calculate interest earned
    interest_earned = final_amount - start_amount

    print("\n--- Interest Result ---")
    print("Starting amount: $", format(start_amount, ".2f"))
    print("Months:", months)
    print("Final amount: $", format(final_amount, ".2f"))
    print("Interest earned: $", format(interest_earned, ".2f"))


def run_app():
    # Keeps program running
    app_running = True

    # Nobody logged in yet
    current_user = None

    while app_running:

        if current_user is None:
            # Show first menu
            main_menu()

            choice = utils.ask_menu_option(
                "Please enter menu number 1, 2, or 3: ",
                ["1", "2", "3"]
            )

            if choice == "1":
                current_user = auth.register_user()

            elif choice == "2":
                current_user = auth.login_user()

            elif choice == "3":
                print("Thank you for using the CLI Banking App.\n")
                app_running = False

        else:
            # Show banking menu
            banking_menu(current_user)

            choice = utils.ask_menu_option(
                "Please enter menu number 1 through 13: ",
                ["1", "2", "3", "4", "5", "6",
                 "7", "8", "9", "10", "11", "12", "13"]
            )

            if choice == "1":
                create_bank_account(current_user)

            elif choice == "2":
                show_user_accounts(current_user)

            elif choice == "3":
                selected_account = choose_saved_account(current_user)

                if selected_account is not None:
                    amount = utils.ask_for_money("Please enter deposit amount: ")

                    transactions.deposit_money(
                        selected_account,
                        current_user,
                        amount
                    )

                    save_selected_account(current_user, selected_account)

            elif choice == "4":
                selected_account = choose_saved_account(current_user)

                if selected_account is not None:
                    amount = utils.ask_for_money("Please enter withdrawal amount: ")

                    transactions.withdraw_money(
                        selected_account,
                        current_user,
                        amount
                    )

                    save_selected_account(current_user, selected_account)

            elif choice == "5":
                transfer_between_accounts(current_user)

            elif choice == "6":
                reports.show_all_transactions(current_user)

            elif choice == "7":
                reports.search_by_transaction_id(current_user)

            elif choice == "8":
                reports.sort_by_amount(current_user)

            elif choice == "9":
                reports.sort_by_date(current_user)

            elif choice == "10":
                reports.export_csv(current_user)

            elif choice == "11":
                interest_calculator()

            elif choice == "12":
                plotting.plot_transaction_amounts(current_user)

            elif choice == "13":
                print("You have been logged out.")
                current_user = None

            utils.wait_user()


# Start program
run_app()