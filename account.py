class Account:
    def __init__(self, account, balance):
        self.account = account
        self.balance = balance
    
    def credit(self , amount):
        self.balance += amount
        return self.balance
    
    def debit(self , amount):
        self.balance -= amount
        return self.balance
    
    def bal(self): 
        return self.balance
    
a = Account(123, 800)
print(a.credit(200))
    
        