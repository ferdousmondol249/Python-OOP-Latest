# use for change the privet variable data

class AtmMachine:
    def __init__(self, balance):
        self.__balance=balance

    def get_balance(self):
        return self.__balance
    
    def set_balance(self, amount):
        self.__balance+=amount

obj= AtmMachine(1000)
print(obj.get_balance())
obj.set_balance(500)
print(obj.get_balance())