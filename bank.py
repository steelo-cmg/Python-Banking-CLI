'''
This program is a Basic Banking app. It includes the following features:
Checking Balance
Money Deposits
Money Withdrawals
Money Transfers
User Accounts using JSON.
Transaction History/Statement
'''
import json


def load_accounts():
    '''
    This function opens the JSON file where the uses data is stored.
    '''
    with open("bankaccounts.json", "r") as f:
        data = json.load(f)
        return data


accounts = load_accounts()  # this variables stores the load_accounts function-
# inside it.


def save_accounts(accounts):
    '''
    This functions opens and writes inside the JSON files where user data is 
    stored.
    '''
    with open("bankaccounts.json", "w+") as f:
        json.dump(accounts, f, indent=4)


def money_transfers(user_sender):
    '''
    This function allows users to send each other money
    only if an account exits within the system/JSON File
    '''
    recipient = input("Please enter the name under the "
                      "recipient's account.").lower()
    recipient_account = None
    for user in accounts.values():
        if user["name"].lower() == recipient:
            recipient_account = user
            print(f"{recipient_account["name"]} found!")
            break
    if recipient_account is None:
        print("User not found.")
        return
    if recipient_account == user_sender:
        print("You cannot transfer money into your own account: ")
        return
    try:
        amount = float(input("Please enter ther amount you'd like to "
                             "transfer: R"))
        if amount <= 0:
            print('Please enter an amount greater than 0.')
        elif amount > user_sender["balance"]:
            user_sender["history"].append(f"Insufficient funds to make "
                                          f"this transfer:"
                                          f"\n Amount: R{amount:.2f}")
            print("You have insufficient funds to make this transfer")
        else:
            user_sender["balance"] -= amount
            recipient_account["balance"] += amount
            user_sender["history"].append(f"-R{amount:.2f}: Transfer"
                                          f" to {recipient_account["name"]}")
            recipient_account["history"].append(f"+ R{amount:.2f}: Transfer "
                                                f"from {user_sender["name"]}")
            save_accounts(accounts)
            print(f"R{amount:.2f} successfully transferred to {recipient}!")
    except ValueError:
        print('Please enter a valid amount.')


def bank_menu(user):
    '''
    This function allow the user to take action in their Bank account.
    Checking balance
    Depositing money
    Withdrawing money.
    '''
    while True:
        try:
            option = int(input('\n1. Check your balance'
                               '\n2. Deposit Money'
                               '\n3. Withdraw Money'
                               '\n4. Transaction History'
                               '\n5. Money Transfer'
                               '\n6. Exit'
                               '\nPlease choose a valid option '
                               'from the above: '))
  
            if option == 1:
                print(f"Your balance R{user['balance']:.2f}")

            elif option == 2:
                try:
                    deposit_amount = float(input('Enter the amount: R'))
                    if deposit_amount <= 0:
                        user['history'].append(f"Deposit Reversal "
                                               f"- R{deposit_amount:.2f}")
                        save_accounts(accounts)
                        print('Please deposit an amount greater than 0.')
                    else:
                        user['balance'] += deposit_amount  # adding the  -
                        user['history'].append(f" + R{deposit_amount}")
                        save_accounts(accounts)
                        # - deposited amount to the existing balance
                        print(f"R{deposit_amount:.2f} has been deposited"
                              " into your account.")
                except ValueError:
                    print('Please enter a valid amount.')

            elif option == 3:
                try:
                    withdraw = float(input('Please enter the amount you would '
                                           'like to withdraw: R'))
                    if withdraw <= 0:
                        print('Please enter an amount greater than 0.')
                    elif withdraw > user['balance']:
                        save_accounts(accounts)
                        user['history'].append("Transaction Declined - "
                                               "Insufficient Funds")
                        save_accounts(accounts)
                        print('You have insufficient funds to make this '
                              'withdrawal.')
                    else:
                        user['balance'] -= withdraw  # withdrawing the amount -
                        # added by the user from the existing balance.
                        user['history'].append(f" -R{withdraw:.2f} - "
                                               "Withdrawal")
                        save_accounts(accounts)
                        print(f"You succesfully withdrew R{withdraw:.2f} from "
                              "your account.")
                except ValueError:
                    print('Please enter a valid amount.')

            elif option == 4:
                if not user['history']:
                    print('No transactions under this account have'
                          ' been processed.')
                else:
                    for item in user['history']:
                        print(item)

            elif option == 5:
                money_transfers(user)

            elif option == 6:
                print('Thank you for visiting our banking system.')
                return user['balance']  # keeping the user's balance.

            else:
                print('Please choose a valid option.')
    
        except ValueError:
            print('Please enter a valid option. ')


def register():
    '''
    This functions allows a user to create a new account. If a name
    exits inside the accounts dictionary, it requests the user
    to enter a new name. Once the name does not match, it adds the new user
    to the accounts dictionary
    '''
    new_user = input('Please enter your name: ').lower()
    for user in accounts.values():
        if user["name"].lower() == new_user:
            print('Please enter a different name. This name already exits')
            return

    while True:
        try:
            new_pin = int(input('Enter a 4 digit PIN: '))
            if 1000 <= new_pin <= 9999:
                print(f'You are now registered. Welcome, {new_user} ')
            else:
                print('Please enter a 4 digit PIN.')
            new_id = f'user_{len(accounts) + 1}'
            accounts[new_id] = {
                    'name': new_user,
                    'pin': new_pin,
                    'balance': 0,
                    'history': []
            }
            save_accounts(accounts)
            break
        except ValueError:
            print('Invalid PIN. Please enter numbers only.')


def login():
    '''
    This function allows the user to login into their account under certain
    conditions:
    They must have an already existing account.
    They only get three attempts to enter the correct details or the
    program shuts down.
    '''
    attempts = 3
    while attempts > 0:
        try:
            user_name = input('Please enter the name under '
                              'your account: ').strip().lower()
            user_password = int(input('Please enter your 4 digit PIN code: '))
            for user in accounts.values():
                if user['name'].lower() == user_name and user['pin'] == user_password:
                    print(f'Welcome back, {user_name}')
                    return user
            attempts -= 1
            print(f'Remaining attempts: {attempts}. Please try again later.')
        except ValueError:
            print('Please enter the correct login credentials.')


def main_menu():
    while True:
        '''
        This function allows users to:
        Login
        Register
        Exit
        '''
        try:
            print('*****************************************')
            print('Welcome to the Python CLI Bank.')
            user_option = int(input('\n1. Register with Python CLI'
                                    '\n2. Login into your Account'
                                    '\n3. Exit'
                                    '\n Please choose an option below: '))
            if user_option == 1:
                register()
            elif user_option == 2:
                current_user = login()
                if current_user is not None:
                    bank_menu(current_user)
                else:
                    print('Login unsuccesful. Please try again')
                    break
            elif user_option == 3:
                print('Thank you for using Python CLI Bank. Goodbye!')
                break
            else:
                print('Please choose a valid option.')
        
        except ValueError:
            print('Please choose a valid option.')


main_menu()