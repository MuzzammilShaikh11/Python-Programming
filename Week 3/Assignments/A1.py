"""
Bank Account Class
Create a class with methods deposit , withdraw and show balance
"""

class Account:
    def __init__(self):
        self.balance = 0
        self.userId =  "UserXYZ"
    def show_balance(self):
        print(f"You have a balance  of {self.balance} rupess")
    def deposit(self , amount):
        self.balance += amount
        print(f"Deposit of  {amount} rupees is successful")
    def withdraw(self , amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"Withdrawal of {amount} rupees is successful")
        else :
            print("Transaction failed")


print("MENU:","1. CHeck balance","2. Deposit","3. Withdraw","4. Exit",sep="\n")
ac = Account()
print(f"User id : {ac.userId}")
while(True):
    choice = int(input("Enter choice : "))
    if(choice == 4 ):
        print("Exiting.....")
        exit()
    match choice :
        case 1 :
            ac.show_balance()
        case 2 :
            amount = float(input("Enter the amount to deposit : "))
            ac.deposit(amount)
        case 3 :
            amount = float(input("Enter thr amount to withdraw : "))
            ac.withdraw(amount)
        case default:
            print("Invalid choice")
            