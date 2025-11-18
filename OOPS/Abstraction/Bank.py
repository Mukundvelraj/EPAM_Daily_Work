"""Create a BankAccount class with methods to deposit, 
withdraw, and check balance. Add a feature to calculate interest yearly.
"""

class InsufficientBalanceError(Exception):
    pass

class Bank_Check:
    def __init__(self,balance):
        self.balance = balance
        print(f"The Balance in the Account {self.balance}")

class Deposit_Bank(Bank_Check):
    def deposit_amount(self,deposit):
        self.deposit = deposit
        self.balance += self.deposit
        print(f"The Amount deposited {self.deposit} & the Balance after deposit {self.balance}")
    
class Withdrawl_Bank(Bank_Check):
    def withdrawl_amount(self,withdrawal):
        self.withdrawal = withdrawal
        if self.balance >= self.withdrawal:
            self.balance = self.balance - self.withdrawal
            print(f"The Amount want to be debited {self.withdrawal} & after the withdrwal the balance : {self.balance}")
        else:
            raise InsufficientBalanceError("The Withdrwal is more than the Balance amount")
        
class Interest_Bank(Bank_Check):
    def interest_rate(self,rate,year):
        self.rate = rate
        self.year = year
        interest = (self.balance * self.rate * self.year)/100
        total = self.balance + interest
        print(f"Total amount after {self.year} years = ₹{total}")

try:
    Obj = Bank_Check(10000)
    Obj1 = Deposit_Bank(Obj.balance)
    Obj1.deposit_amount(5000)
    Obj2 = Withdrawl_Bank(Obj1.balance)
    Obj2.withdrawl_amount(3000)
    Obj3 = Interest_Bank(Obj2.balance)
    Obj3.interest_rate(9,5)
except InsufficientBalanceError as E:
    print(f" Custom Exception: {E}")