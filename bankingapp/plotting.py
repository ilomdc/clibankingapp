
# This file creates charts for the banking app

import matplotlib.pyplot as plt
import transactions


def plot_transaction_amounts(username):
    # Get transaction list
    records = transactions.transaction_history

    # Check if list is empty
    if len(records) == 0:
        print("No transactions to graph.")
        return

    # Create empty lists for graph data
    labels = []
    amounts = []

    # Loop through every transaction
    for item in records:
        if item["user"] == username:
            # Save transaction type
            labels.append(item["type"])

            # Save transaction amount
            amounts.append(item["amount"])

    # Create bar chart
    plt.bar(labels, amounts)

    # Add chart title
    plt.title("Transaction Amounts")

    # Label x-axis
    plt.xlabel("Transaction Type")

    # Label y-axis
    plt.ylabel("Amount ($)")

    # Show chart on screen
    plt.show()


def plot_balance_growth(start_balance):
    # Example balances for chart
    month_names = ["Jan", "Feb", "Mar", "Apr"]

    # Fake growth values for demo
    balances = [
        start_balance,
        start_balance + 50,
        start_balance + 120,
        start_balance + 200
    ]

    # Create line graph
    plt.plot(month_names, balances, marker="o")

    # Add title
    plt.title("Balance Growth")

    # Axis labels
    plt.xlabel("Month")
    plt.ylabel("Balance ($)")

    # Show graph
    plt.show()