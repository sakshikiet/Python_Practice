class Account:
    __name = "SBI"
    def __init__(self, account, password):
        self.account = account
        self.__password = password

    def internal(self):
        print(self.__password)

s1 = Account('123',234)
s1.internal()