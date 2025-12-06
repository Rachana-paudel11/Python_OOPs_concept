'''
Create Account class with 2 attributes- balance & account no. 
create methods for debit credit and printing the balance'''

class Account:
    def __init__(self, balance, acc_number):
        self.balance = balance
        self.acc_number = acc_number
    
    def debit(self, amount):
        self.balance -= amount
        print(f"Debit Amount: {amount}")
        self.details()
        
    def credit(self, amount):
        self.balance += amount
        print(f"Credit Amount: {amount}")
        self.details()
        
        
        
    def details(self):
        print(f"Current balance: {self.balance}")
        
acc1 = Account(10000, 123456)
acc1.debit(200)
acc1.credit(1000)
