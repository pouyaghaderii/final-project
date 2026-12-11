class User:
                       
    def __init__(self, name, password):
                                               
        self.name = name
        self.password = password
                                                        
        self.accounts = []

    def add_account(self, account):
                                       
        self.accounts.append(account)

    def show_info(self):
                                                   
        print(f"User: {self.name}")
        print(f"Number of accounts: {len(self.accounts)}")
                                                                        
        for account in self.accounts:
            print(f"Account number: {account.number}")
            print(f"Account balance: {account.balance}")

class Account:
                      
    def __init__(self, number, balance):
                                              
        self.number = number
        self.balance = balance

    def deposit(self, amount):
                                         
        self.balance += amount

    def withdraw(self, amount):
                                                                                            
        if amount <= self.balance:
            self.balance -= amount
            return True
                                             
        else:
            return False

class Admin(User):
                       
    def __init__(self, name, password):
                                                                      
        super().__init__(name, password)
                                                                               
        self.bank = {}

    def add_user(self, user):
                                                                                           
        self.bank[user.name] = user.accounts

    def show_bank_info(self):
                                          
        for name, accounts in self.bank.items():
                                                        
            print(f"User: {name}")
            print(f"Number of accounts: {len(accounts)}")
                                                                            
            for account in accounts:
                print(f"Account number: {account.number}")
                print(f"Account balance: {account.balance}")
                                               
import datetime

national_codes = []

user_id = 0
                         
def __init__(self, name, family_name, father_name, birth_date, city, mobile_number, national_code, landline_number=None):
                                                                  
    if national_code in national_codes:
        raise ValueError("National code already exists")
                                                      
    else:
        national_codes.append(national_code)
                                                                                                     
    self.name = name
    self.family_name = family_name
    self.father_name = father_name
    self.birth_date = birth_date
    self.city = city
    self.mobile_number = mobile_number
    self.landline_number = landline_number
    self.national_code = national_code
                                                    
    self.accounts = []
                                                                             
    global user_id                                       
    user_id += 1                                    
    self.id = user_id                                                

def show_info(self):
                                                                                                                
    print(f"Name: {self.name}")
    print(f"Family name: {self.family_name}")
    print(f"Father name: {self.father_name}")
    print(f"Birth date: {self.birth_date}")
    print(f"City: {self.city}")
    print(f"Mobile number: {self.mobile_number}")
    print(f"Landline number: {self.landline_number}")
    print(f"National code: {self.national_code}")
    print(f"User ID: {self.id}")
                                         
    print(f"Number of accounts: {len(self.accounts)}")
                                                                                  
    for account in self.accounts:
        print(f"Account number: {account.number}")
        print(f"Account balance: {account.balance}")
        print(f"Account opening date: {account.opening_date}")

def __init__(self, number, balance):
                                          
    self.number = number
    self.balance = balance
                                                                        
    self.opening_date = datetime.date.today()

def show_transactions(self):
                             
    print(f"Account number: {self.number}")
    print(f"Account balance: {self.balance}")
                                                  
    print(f"Number of deposits: {len(self.deposits)}")
    for deposit in self.deposits:
        print(f"Deposit amount: {deposit.amount}")
        print(f"Deposit date: {deposit.date}")
        print(f"Deposit time: {deposit.time}")
        print(f"Deposit description: {deposit.description}")
    print(f"Number of withdrawals: {len(self.withdrawals)}")
    for withdrawal in self.withdrawals:
        print(f"Withdrawal amount: {withdrawal.amount}")
        print(f"Withdrawal date: {withdrawal.date}")
        print(f"Withdrawal time: {withdrawal.time}")
        print(f"Withdrawal description: {withdrawal.description}")

class Transaction:
                             
    def __init__(self, amount, description):
                                                          
        self.amount = amount
        self.description = description
                                                                                       
        self.date = datetime.date.today()
        self.time = datetime.datetime.now().time()

    def deposit(self, amount, description):
                                         
        self.balance += amount
                                                                           
        deposit = Transaction(amount, description)
                                                                 
        if not hasattr(self, "deposits"):
            self.deposits = []
                                                    
        self.deposits.append(deposit)

    def withdraw(self, amount, description):
                                                                                            
        if amount <= self.balance:
            self.balance -= amount
                                                                                
            withdrawal = Transaction(amount, description)
                                                                       
            if not hasattr(self, "withdrawals"):
                self.withdrawals = []
                                                           
            self.withdrawals.append(withdrawal)
            return True
                                          
        else:
            return False

    def delete_account(self):
                                                     
        self.user.accounts.remove(self)
                                      
        print(f"Account number {self.number} deleted successfully")

    def change_name(self, new_name):
                                    
        self.user.name = new_name
                                    
        print(f"Name changed to {new_name}")
    
    def change_family_name(self, new_family_name):
                                             
        self.user.family_name = new_family_name
                                             
        print(f"Family name changed to {new_family_name}")
    
    def change_father_name(self, new_father_name):
                                        
        self.user.father_name = new_father_name
                                        
        print(f"Father name changed to {new_father_name}")
    
    def change_birth_date(self, new_birth_date):
                                           
        self.user.birth_date = new_birth_date
                                           
        print(f"Birth date changed to {new_birth_date}")
    
    def change_city(self, new_city):
                                    
        self.user.city = new_city
                                    
        print(f"City changed to {new_city}")
    
    def change_mobile_number(self, new_mobile_number):
                                             
        self.user.mobile_number = new_mobile_number
                                             
        print(f"Mobile number changed to {new_mobile_number}")
    
    def change_landline_number(self, new_landline_number):
                                           
        self.user.landline_number = new_landline_number
                                           
        print(f"Landline number changed to {new_landline_number}")

class CurrentAccount(Account):
                           
    def __init__(self, number, balance, user):
                                                                                
        super().__init__(number, balance, user)
                                                             
        self.max_withdrawal = 10000000

    def withdraw(self, amount, description):
                                                                          
        if amount > self.max_withdrawal:
            raise ValueError("Amount exceeds the maximum withdrawal limit")
                                                                                       
        else:
            return super().withdraw(amount, description)

class SavingsAccount(Account):
                               
    def __init__(self, number, balance, user):
                                                                                
        super().__init__(number, balance, user)
                                                      
        self.interest_rate = 0.15

    def calculate_interest(self):
                                                                       
        interest = self.balance * self.interest_rate / 12
                                                         
        print(f"Interest: {interest:.2f}")
        return interest

class QarzolHasanehAccount(Account):
                                 
    def __init__(self, number, balance, user):
                                                                                 
        super().__init__(number, balance, user)
                                                   
        if balance < 0:
                                                 
            raise ValueError("Balance cannot be negative for QarzolHasaneh account")

    def withdraw(self, amount, description):
                                                              
        if amount > self.balance:
            raise ValueError("Balance cannot be negative for QarzolHasaneh account")
                                                                                        
        else:
            return super().withdraw(amount, description)

import mysql.connector

connection = mysql.connector.connect(user="username", password="password", database="bank")

cursor = connection.cursor()

def create_tables():
                                                                                                                                       
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT PRIMARY KEY, name VARCHAR(255), family_name VARCHAR(255), father_name VARCHAR(255), birth_date DATE, city VARCHAR(255), mobile_number VARCHAR(255), landline_number VARCHAR(255), national_code VARCHAR(255))")

    cursor.execute("CREATE TABLE IF NOT EXISTS accounts (number INT PRIMARY KEY, balance DECIMAL(15,2), opening_date DATE, user_id INT, FOREIGN KEY (user_id) REFERENCES users(id))")

    cursor.execute("CREATE TABLE IF NOT EXISTS transactions (id INT PRIMARY KEY AUTO_INCREMENT, amount DECIMAL(15,2), description VARCHAR(255), date DATE, time TIME, account_number INT, FOREIGN KEY (account_number) REFERENCES accounts(number))")

def save_user(user):
                                                                                       
    cursor.execute("INSERT INTO users (id, name, family_name, father_name, birth_date, city, mobile_number, landline_number, national_code) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)", (user.id, user.name, user.family_name, user.father_name, user.birth_date, user.city, user.mobile_number, user.landline_number, user.national_code))
                                  
    connection.commit()

def save_account(account):
                                                                                         
    cursor.execute("INSERT INTO accounts (number, balance, opening_date, user_id) VALUES (%s, %s, %s, %s)", (account.number, account.balance, account.opening_date, account.user.id))
                                  
    connection.commit()

def save_transaction(transaction):
                                                                                                        
    cursor.execute("INSERT INTO transactions (amount, description, date, time, account_number) VALUES (%s, %s, %s, %s, %s)", (transaction.amount, transaction.description, transaction.date, transaction.time, transaction.account.number))
                                  
    connection.commit()

import sys

def get_input(prompt):
                            
    print(prompt)
                           
    input = sys.stdin.readline().strip()
                     
    return input

def show_main_menu():
                       
    print("Welcome to the bank system. Please choose an option:")
    print("1. Create a new user")
    print("2. Login as an existing user")
    print("3. Login as admin")
    print("4. Exit")

def show_user_menu(user):
                       
    print(f"Hello {user.name}. Please choose an option:")
    print("1. Show user info")
    print("2. Create a new account")
    print("3. Delete an account")
    print("4. Show account info")
    print("5. Deposit to an account")
    print("6. Withdraw from an account")
    print("7. Show transactions of an account")
    print("8. Change user info")
    print("9. Logout")

def show_admin_menu(admin):
                       
    print(f"Hello {admin.name}. Please choose an option:")
    print("1. Show admin info")
    print("2. Show bank info")
    print("3. Logout")

def create_user():
                                        
    name = get_input("Enter your name:")
    family_name = get_input("Enter your family name:")
    father_name = get_input("Enter your father name:")
    birth_date = get_input("Enter your birth date (YYYY-MM-DD):")
    city = get_input("Enter your city:")
    mobile_number = get_input("Enter your mobile number:")
    landline_number = get_input("Enter your landline number (optional):")
    national_code = get_input("Enter your national code:")
                                                     
    user = User(name, family_name, father_name, birth_date, city, mobile_number, landline_number, national_code)
                                        
    save_user(user)
                          
    print(f"User {user.name} created successfully")

def login_user():
                                        
    user_id = get_input("Enter your user ID:")
    national_code = get_input("Enter your national code:")
                                                                                      
    cursor.execute("SELECT * FROM users WHERE id=%s AND national_code=%s", (user_id, national_code))
                        
    result = cursor.fetchone()
                                                           
    if result:
                                                                      
        user = User(result[1], result[2], result[3], result[4], result[5], result[6], result[7], result[8])
        user.id = result[0]                                           
                               
        print(f"Welcome {user.name}")
                              
        return user
                                                        
    else:
                       
        print("Invalid user ID or national code")
                         
        return None

def login_admin():
                                         
    name = get_input("Enter your name:")
    password = get_input("Enter your password:")
                                                                                 
    cursor.execute("SELECT * FROM admins WHERE name=%s AND password=%s", (name, password))
                        
    result = cursor.fetchone()
                                                           
    if result:
                                                                       
        admin = Admin(result[1], result[2])
        admin.id = result[0]                                           
                               
        print(f"Welcome {admin.name}")
                              
        return admin
                                                        
    else:
                       
        print("Invalid name or password")
                         
        return None

def create_account(user):
                                        
    number = get_input("Enter the account number:")
    balance = get_input("Enter the initial balance:")
    type = get_input("Enter the account type (C for current, S for savings, Q for qarzolhasaneh):")
                                                                                   
    if type == "C":
        account = CurrentAccount(number, balance, user)
    elif type == "S":
        account = SavingsAccount(number, balance, user)
    elif type == "Q":
        account = QarzolHasanehAccount(number, balance, user)
    else:
                                                      
        raise ValueError("Invalid account type")
                                                  
    user.accounts.append(account)
                                       
    save_account(account)
                          
    print(f"Account {account.number} created successfully")

def delete_account(user):
                                                   
    number = get_input("Enter the account number to delete:")
                                                          
    account = user.find_account_by_number(number)
                                                                      
    if account:
        account.delete_account()
                                   
    else:
        print("Account not found")

def show_account_info(user):
                                                   
    number = get_input("Enter the account number to show info:")
                                                          
    account = user.find_account_by_number(number)
                                                                 
    if account:
        account.show_info()
                                   
    else:
        print("Account not found")

def deposit_to_account(user):
                                                    
    number = get_input("Enter the account number to deposit to:")
                                                           
    account = user.find_account_by_number(number)
                                                                   
    if account:
        amount = get_input("Enter the amount to deposit:")
        description = get_input("Enter the description of deposit:")
                                                    
        account.deposit(amount, description)
                               
        print(f"Deposit successful. New balance: {account.balance}")
                                    
    else:
        print("Account not found")

def withdraw_from_account(user):
                                                    
    number = get_input("Enter the account number to withdraw from:")
                                                           
    account = user.find_account_by_number(number)
                                                                    
    if account:
        amount = get_input("Enter the amount to withdraw:")
        description = get_input("Enter the description of withdrawal:")
                                                                                          
        result = account.withdraw(amount, description)
                                                                
        if result:
                                   
            print(f"Withdrawal successful. New balance: {account.balance}")
                                                       
        else:
                           
            print("Insufficient balance")
                                    
    else:
        print("Account not found")

def show_transactions_of_account(user):
                                                   
    number = get_input("Enter the account number to show transactions:")
                                                          
    account = user.find_account_by_number(number)
                                                                         
    if account:
        account.show_transactions()
                                   
    else:
        print("Account not found")

def change_user_info(user):
                                                   
    number = get_input("Enter the account number to change info:")
                                                          
    account = user.find_account_by_number(number)
                                                                
    if account:
        print("Please choose an option to change:")
        print("1. Name")
        print("2. Family name")
        print("3. Father name")
        print("4. Birth date")
        print("5. City")
        print("6. Mobile number")
        print("7. Landline number")
                                                
        option = get_input("Enter your option:")
                                                                  
        if option == "1":
                             
            new_name = get_input("Enter your new name:")
            account.change_name(new_name)
        elif option == "2":
                                      
            new_family_name = get_input("Enter your new family name:")
            account.change_family_name(new_family_name)
        elif option == "3":
                                 
            new_father_name = get_input("Enter your new father name:")
            account.change_father_name(new_father_name)
        elif option == "4":
                                    
            new_birth_date = get_input("Enter your new birth date (YYYY-MM-DD):")
            account.change_birth_date(new_birth_date)
        elif option == "5":
                             
            new_city = get_input("Enter your new city:")
            account.change_city(new_city)
        elif option == "6":
                                      
            new_mobile_number = get_input("Enter your new mobile number:")
            account.change_mobile_number(new_mobile_number)
        elif option == "7":
                                    
            new_landline_number = get_input("Enter your new landline number (optional):")
            account.change_landline_number(new_landline_number)
        else:
                                                       
            print("Invalid option")
                                   
    else:
        print("Account not found")

def show_bank_info():
                                                                   
    cursor.execute("SELECT COUNT(*) FROM users")
                         
    user_count = cursor.fetchone()[0]
                           
    print(f"Total users: {user_count}")
                                                                      
    cursor.execute("SELECT COUNT(*) FROM accounts")
                         
    account_count = cursor.fetchone()[0]
                           
    print(f"Total accounts: {account_count}")
                                                                              
    cursor.execute("SELECT SUM(balance) FROM accounts")
                          
    total_balance = cursor.fetchone()[0]
                                  
    print(f"Total balance: {total_balance}")

def run():
                                        
    create_tables()
                                                           
    active_user = None
                                                          
    while True:
                                                                        
        if not active_user:
            show_main_menu()
                                                        
            option = get_input("Enter your option:")
                                                                      
            if option == "1":
                                     
                create_user()
            elif option == "2":
                                                                                              
                active_user = login_user()
            elif option == "3":
                                                                                     
                active_user = login_admin()
            elif option == "4":
                                                          
                print("Goodbye")
                break
            else:
                                                           
                print("Invalid option")
                                                                     
        else:
                                                                          
            if isinstance(active_user, User):
                show_user_menu(active_user)
                                                             
                option = get_input("Enter your option:")
                                                                          
                if option == "1":
                                         
                    active_user.show_info()
                elif option == "2":
                                                   
                    create_account(active_user)
                elif option == "3":
                                            
                    delete_account(active_user)
                elif option == "4":
                                                      
                    show_account_info(active_user)
                elif option == "5":
                                                 
                    deposit_to_account(active_user)
                elif option == "6":
                                                  
                    withdraw_from_account(active_user)
                elif option == "7":
                                                         
                    show_transactions_of_account(active_user)
                elif option == "8":
                                         
                    change_user_info(active_user)
                elif option == "9":
                                                                                  
                    print(f"Goodbye {active_user.name}")
                    active_user = None
                else:
                                                               
                    print("Invalid option")
                                                                           
            elif isinstance(active_user, Admin):
                show_admin_menu(active_user)
                                                             
                option = get_input("Enter your option:")
                                                                          
                if option == "1":
                                         
                    active_user.show_info()
                elif option == "2":
                                        
                    active_user.show_bank_info()
                elif option == "3":
                                                                                 
                    print(f"Goodbye {active_user.name}")
                    active_user = None
                else:
                                                               
                    print("Invalid option")
            else:
                                                                
                print("Unknown user type")
                break

run()
