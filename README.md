# CLI Banking App by Iris Lopez

## Project Overview

The CLI Banking App is a command-line Python application that simulates a real banking system. Users can register, log in, create multiple bank accounts, deposit money, withdraw money, transfer money between accounts, calculate savings interest, generate reports, export data to CSV, and view transaction graphs.

This project demonstrates important Python programming concepts such as object-oriented programming, recursion, file handling, data structures, and modular design.

---

## Features

### User Features
- Register new users
- Secure login system
- Password hashing using SHA256
- Unique user IDs

Examples:
- U0001
- U0002

---

### Bank Account Features
- Create multiple accounts per user
- Checking accounts
- Savings accounts
- Unique account IDs

Examples:
- C0001 = Checking Account
- S0001 = Savings Account

---

### Transaction Features
- Deposit money
- Withdraw money
- Transfer money between accounts
- View transaction history
- Unique transaction IDs

Examples:
- T0001
- T0002

---

### Reports and Data Features
- Search transaction by ID
- Sort transactions by amount
- Sort transactions by date
- Export transactions to CSV
- Save data using JSON files

---

### Graphing Features
- Generate transaction charts using Matplotlib

---

### Recursion Feature

Savings accounts earn 3% monthly interest.

The project includes a recursive interest calculator that calculates future savings growth over time.

Example:

$1000 for 5 months at 3%

---

## Python Concepts Used

This project demonstrates:

- Variables
- Loops
- Conditionals
- Functions
- Classes and Objects
- Inheritance
- Recursion
- Lists
- Dictionaries
- File Handling
- JSON Storage
- CSV Export
- Data Sorting
- Error Handling
- Modules
- Graphing with Matplotlib

---

## Project Files

- main.py
- auth.py
- accounts.py
- transactions.py
- reports.py
- plotting.py
- storage.py
- utils.py

---

## Data Files Created Automatically

- data/users.json
- data/accounts.json
- data/transactions.json
- data/id_counters.json

---

## How to Run the Program

Open terminal in the project folder and run:

```bash
python main.py

```
## Example Banking Menu

1. Create Bank Account
2. View My Bank Accounts
3. Deposit Money
4. Withdraw Money
5. Transfer Money Between Accounts
6. View Transaction History
7. Search Transaction by ID
8. Sort Transactions by Amount
9. Sort Transactions by Date
10. Export Transactions to CSV
11. Savings Interest Calculator
12. Show Transaction Graph
13. Logout

## What I Learned

While building this project, I learned how to organize a Python program into multiple files, create classes with inheritance, save data using JSON, create reports, use recursion in a real-world example, and build a complete interactive command-line application.

I also learned how important planning, testing, debugging, and user-friendly menus are when developing software.

## Future Improvements
- Add account deletion
- Hide password while typing
- Add monthly bank fees automatically
- Add transfers between users
- Create GUI version using Tkinter
- Add database version using SQL

## Author

Created by: Iris F. Lopez

Python Final Project Submission.
