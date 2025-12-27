class AccountHolder:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def get_balance(self):
        return self.__balance
    

ah=AccountHolder(5000)
ah.deposit(2000)
print(ah.get_balance())