
# This file creates account classes for the banking app


class BankAccount:
    # This is the parent class for all bank accounts
    def __init__(self, account_id, owner_name, balance=0):
        # Store account ID
        self.account_id = account_id

        # Store account owner
        self.owner_name = owner_name

        # Store account balance
        self.balance = balance

    def deposit(self, amount):
        # Add money to account balance
        self.balance = self.balance + amount

        print("Deposit completed.")
        return self.balance

    def withdraw(self, amount):
        # Check if there is enough money
        if amount > self.balance:
            print("There is not enough money in account.")
            return False

        # Subtract money from balance
        self.balance = self.balance - amount

        print("Withdrawal has been completed. \n")
        return True

    def show_account_info(self):
        # Show basic account information
        print("\n--- Account Information ---")
        print("Account ID:", self.account_id)
        print("Owner:", self.owner_name)
        print("Balance: $", format(self.balance, ".2f"))


class CheckingAccount(BankAccount):
    # Checking account inherits from BankAccount
    def __init__(self, account_id, owner_name, balance=0):
        # Use parent class setup
        super().__init__(account_id, owner_name, balance)

        # Checking account monthly fee
        self.monthly_fee = 5

    def show_account_info(self):
        # Show checking account information
        print("\n--- Checking Account ---")
        print("Account ID:", self.account_id)
        print("Owner:", self.owner_name)
        print("Balance: $", format(self.balance, ".2f"))
        print("Monthly fee: $", self.monthly_fee)


class SavingsAccount(BankAccount):
    # Savings account inherits from BankAccount
    def __init__(self, account_id, owner_name, balance=0):
        # Use parent class setup
        super().__init__(account_id, owner_name, balance)

        # Savings account earns 3% monthly interest
        self.monthly_interest_rate = 0.03

    def add_one_month_interest(self):
        # Calculate one month of interest
        interest = self.balance * self.monthly_interest_rate

        # Add interest to balance
        self.balance = self.balance + interest

        print("One month of interest added.")
        return self.balance

    def show_account_info(self):
        # Show savings account information
        print("\n--- Savings Account ---")
        print("Account ID:", self.account_id)
        print("Owner:", self.owner_name)
        print("Balance: $", format(self.balance, ".2f"))
        print("Monthly interest rate: 3%")


def calculate_interest_recursively(start_amount, months):
    # Base case: if months is 0, stop recursion
    if months == 0:
        return start_amount

    # Recursive case: add 3% interest for one month
    new_amount = start_amount + (start_amount * 0.03)

    # Call the same function again with one less month
    return calculate_interest_recursively(new_amount, months - 1)