# Python CLI Banking System 🏦

A command-line banking application built from scratch in pure Python as part of my preparation for the **WeThinkCode_** software development bootcamp. 

The goal of this project is to master core Python fundamentals—functions, loops, dictionaries, error handling, and file persistence—without relying on external libraries or auto-generated code.

## ✨ Current Features
- **Account Registration:** Create a new user account with duplicate-name protection and PIN setup.
- **Balance Inquiry:** View current account balance in Rands (`R`).
- **Deposits & Withdrawals:** Add or withdraw funds with validation against negative amounts and overdrafts.
- **Error Handling:** Built-in `try/except` blocks to prevent crashes from invalid menu or amount inputs.
- **Transaction History:** Built-in transaction History option in the menu. Feature is created inside the nested account dictionary as a list.
- **Money Transfer** Built-in money transfer feature. Accounts that exist inside the JSON data file can transfer money to each other.
## 🚧 Roadmap (In Progress)
- [x] Core ATM menu (`while` loop & input validation)
- [x] Deposit & withdrawal logic with overdraft protection
- [x] New user registration (`register()` function)
- [x] User login & PIN verification (`login()` function)
- [x] Multi-user balances & transaction history (mini-statement)
- [x] Money transfers between accounts
- [x] Persistent storage using JSON (`bankaccounts.json`)
- [ ] GUI Graphical User Interface(HTML, FLASK, CSS)
## 🛠️ Tech Stack
- **Language:** Python 3

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/steelo-cmg/Python-Banking-CLI.git
   ```
2. Navigate into the project folder:
   ```bash
   cd Python-Banking-CLI
   ```
3. Run the script:
   ```bash
   python bank.py
   ```
