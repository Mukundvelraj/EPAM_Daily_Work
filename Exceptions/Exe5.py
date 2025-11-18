"""Design a custom exception InsufficientBalanceError for a wallet application when withdrawal exceeds balance.
"""
class InsufficientBalanceError(Exception):
    pass

class Bank_Check:
    def __init__(self,balance):
        self.balance = balance
        print(f"The Balance in the Account {self.balance}")

    def deposit_amount(self,deposit):
        self.deposit = deposit
        self.balance += self.deposit
        print(f"The Amount deposited {self.deposit} & the Balance after deposit {self.balance}")

    def withdrawl_amount(self,withdrawal):
        self.withdrawal = withdrawal
        if self.balance >= self.withdrawal:
            self.balance = self.balance - self.withdrawal
            print(f"The Amount want to be debited {self.withdrawal} & after the withdrwal the balance : {self.balance}")
        else:
            raise InsufficientBalanceError("The Withdrwal is more than the Balance amount")
try:
    Obj = Bank_Check(1000)
    Obj.deposit_amount(500)
    Obj.withdrawl_amount(3000)

except InsufficientBalanceError as E:
    print(f" Custom Exception: {E}")

