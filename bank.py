'''
This program is a Basic Banking app. It includes the following features:
Checking Balance
Money Deposits
Money Withdrawals
User Accounts using Dictionary
Multi Factor Authentication
'''

accounts = {'alakhe': 2005, 'junior': 2023, 'thando': 2003, 'emihle': 2026}


def bank_menu(balance):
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
                               '\n4. Exit'
                               '\nPlease choose a valid option '
                               'from the above: '))
      
            if option == 1:
                print(f'Your balance R{balance}')

            elif option == 2:
                try:
                    deposit_amount = int(input('Enter the amount: '))
                    if deposit_amount <= 0:
                        print('Please deposit an amount greater than 0.')
                    else:
                        balance += deposit_amount  # adding the deposited -
                        # - amount to the existing balance
                        print(f'R{deposit_amount} has been deposited'
                              ' into your account.')
                except ValueError:
                    print('Please enter a valid amount.')

            elif option == 3:
                try:
                    withdraw = int(input('Please enter the amount you would '
                                         'like to withdraw: '))
                    if withdraw <= 0:
                        print('Please enter an amount greater than 0.')
                    elif withdraw > balance:
                        print('You have insufficient funds to make this '
                              'withdrawal.')
                    else:
                        balance -= withdraw  # withdrawing the amount added -
                        #  by the user from the existing balance.
                        print(f'You succesfully withdrew R{withdraw} from '
                              'your account.')
                except ValueError:
                    print('Please enter a valid amount.')

            elif option == 4:
                print('Thank you for visiting our banking system.')
                return balance  # keeping the user's balance.

            else:
                print('Please choose a valid option.')
    
        except ValueError:
            print('Please enter a valid option. ')


def register():
    '''
    This functions allows a user to create a new account. If a name
    exits inside the accounts dictionary, it requests the user
    to enter a new name.
    '''
    new_user = input('Please enter your name: ')
    if new_user in accounts:
        print('Please enter a different name. This name already exits')
        return

    while True:
        try:
            new_pin = int(input('Enter a 4 - digit PIN: '))
            accounts[new_user] = new_pin  # adding the new user -
            # information inside the accounts dictopnary.
            print(f'Account created. Welcome {new_user}!')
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
            if user_name in accounts and accounts[user_name] == user_password:
                print(f'Welcome back, {user_name}')
                return user_name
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
                    bank_menu(0)
                else:
                    print('Login unsuccesful. Please try again')
                    break
            elif user_option == 3:
                print('Thank you for using Python CLIE Bank. Goodbye!')
            else:
                print('Please choose a valid option.')
           
        except ValueError:
            print('Please choose a valid option.')


main_menu()