class AtmMachine:

    def __init__(self, balance):
        self.__balance=balance

    
    def getBalance(self):
        return self.__balance
    

obj=AtmMachine(10000)
print(obj.getBalance())# value is return by method

print(obj.__balance)# not access