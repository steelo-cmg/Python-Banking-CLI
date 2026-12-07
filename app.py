import json
from flask import Flask, render_template, request, redirect, url_for, session
app = Flask(__name__)
app.secret_key = "alakhe"


def load_accounts():
    '''
    This function opens the JSON file where the uses data is stored.
    '''
    with open("bankaccounts.json", "r") as f:
        data = json.load(f)
        return data


def save_accounts(accounts):
    '''
    This functions opens and writes inside the JSON files where user data is 
    stored.
    '''
    with open("bankaccounts.json", "w+") as f:
        json.dump(accounts, f, indent=4)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login_1():
    accounts = load_accounts()
    name = request.form["name"].strip().lower()
    try:
        pin = int(request.form["pin"])
    except ValueError:
        return redirect(url_for("home"))
    for user_id, user in accounts.items():
        if user["name"].lower() == name and user["pin"] == pin:
            session["user_id"] = user_id
            return redirect(url_for("dashboard"))
        
    return redirect(url_for("home"))

    
@app.route("/register", methods=["POST"])
def register1():
    accounts = load_accounts()
    new_user = request.form["new_user"].strip()
    try:
        new_pin = int(request.form["new_pin"])
    except ValueError:
        return redirect(url_for("home"))

    if not new_user or not (1000 <= new_pin <= 9999):
        return redirect(url_for("home"))

    for user in accounts.values():
        if user["name"].lower() == new_user.lower():
            return redirect(url_for("home"))

    new_id = f"user_{len(accounts) + 1}"
    accounts[new_id] = {
        "name": new_user,
        "pin": new_pin,
        "balance": 0.0,
        "history": []
    }
    save_accounts(accounts)
    return redirect(url_for("home"))


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("home"))

    accounts = load_accounts()
    current_user = accounts[session["user_id"]]
    return render_template("dashboard.html", user=current_user)


@app.route("/deposit", methods=["POST"])
def deposit():
    if "user_id" not in session:
        return redirect(url_for("home"))

    accounts = load_accounts()
    user = accounts[session["user_id"]]
    try:
        amount = float(request.form["amount"])
    except ValueError:
        return redirect(url_for("dashboard"))

    if amount > 0:
        user["balance"] += amount
        user["history"].append(f"+ R{amount:.2f} - Deposit")
        save_accounts(accounts)

    return redirect(url_for("dashboard"))


@app.route("/withdraw", methods=["POST"])
def withdraw():
    if "user_id" not in session:
        return redirect(url_for("home"))

    accounts = load_accounts()
    user = accounts[session["user_id"]]
    try:
        amount = float(request.form["amount"])
    except ValueError:
        return redirect(url_for("dashboard"))

    if 0 < amount <= user["balance"]:
        user["balance"] -= amount
        user["history"].append(f"- R{amount:.2f} - Withdrawal")
        save_accounts(accounts)
    elif amount > user["balance"]:
        user["history"].append(f"Declined withdrawal: R{amount:.2f}")
        save_accounts(accounts)

    return redirect(url_for("dashboard"))


@app.route("/transfer", methods=["POST"])
def transfer():
    if "user_id" not in session:
        return redirect(url_for("home"))

    accounts = load_accounts()
    sender = accounts[session["user_id"]]
    recipient_name = request.form["recipient"].strip().lower()
    try:
        amount = float(request.form["amount"])
    except ValueError:
        return redirect(url_for("dashboard"))

    recipient_account = None
    for account in accounts.values():
        if account["name"].lower() == recipient_name:
            recipient_account = account
            break

    if recipient_account is None or recipient_account == sender:
        return redirect(url_for("dashboard"))

    if 0 < amount <= sender["balance"]:
        sender["balance"] -= amount
        recipient_account["balance"] += amount
        sender["history"].append(f"- R{amount:.2f}: Transfer " 
                                 f"to {recipient_account['name']}")
        recipient_account["history"].append(f"+ R{amount:.2f}: Transfer "
                                            "from {sender['name']}")
        save_accounts(accounts)
    elif amount > sender["balance"]:
        sender["history"].append(f"Insufficient funds for "
                                 f"transfer: R{amount:.2f}")
        save_accounts(accounts)

    return redirect(url_for("dashboard"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)