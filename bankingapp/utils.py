

# Helper functions used in different files of the banking app


def ask_for_money(prompt_text):
    # Keep asking until valid amount is entered
    while True:

        # Ask user for input
        user_input = input(prompt_text)

        try:
            # Converts the text into decimal number
            money = float(user_input)

            # Is the number is positive?
            if money <= 0:
                print("Amount must be more than 0.")
            else:
                # Send amount back
                return money

        except ValueError:
            # In case user types letters or symbols
            print("Please enter numbers only.")


def ask_menu_option(message, valid_options):
    # Keep asking until correct menu option
    while True:

        # Read user choice
        choice = input(message).strip()

        # Check if choice exists in list
        if choice in valid_options:
            return choice

        print("That option does not exist.")


def show_line():
    # Print divider line
    print("-" * 35)


def wait_user():
    # Pause screen until Enter key
    input("\nPress Enter to to view MENU...")