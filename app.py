import json

from flask import Flask, render_template, request
app = Flask(__name__)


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


@app.route("/register", methods=["GET", "POST"])
def register():
    accounts = None
    if request.method == "POST":
        accounts = load_accounts()

    return render_template("register.html", accounts=accounts)


@app.route("/login", methods=["GET", "POST"])
def login():
    accounts = None
    if request.method == "POST":
        accounts = load_accounts()

    return render_template("login.html", accounts=accounts)


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


app.run(debug=True)
