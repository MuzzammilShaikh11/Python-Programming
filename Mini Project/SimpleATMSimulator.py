"""
Simple ATM Simulator
User login (pin-bassed) 
Options : check balance , deposit , withdrw
Use functions for each operations 
"""

account_savings = 0
account_holder = "UserXYZ"

def check_balance() :
    print("Account balance is "+str(account_savings))

def withdraw(withdrawal) : 
    global account_savings
    if withdrawal <= account_savings : 
        print(f"Withdrawal of rupees {withdrawal} is successful")
        account_savings = account_savings - withdrawal
    else :
        print("Withdrawal failed")

def deposit(deposited):
    global account_savings
    print(f"Deposit of rupesss {deposited} is successful")
    account_savings = account_savings + deposited

pin = int(input("Enter pin to login : "))
if pin != 1234 :
    print("Login failed")
else : 
    print(account_holder+" logged in successfully")
    while True : 
        choice = int(input("Enter choice to perform operatiions : "))
        if choice == 4 :
            print("Exiting.....")
            break
        elif choice == 1 :
            check_balance()
        elif choice == 2 :
            withdrawal = int(input("Enter amount to withdraw : "))
            withdraw(withdrawal)
        elif choice == 3 :
            deposited = int(input("Enter amount to be deposited : "))
            deposit(deposited)
        else :
            print("Invalid choice")

