class AtmMachine:
    def __init__(self, balance):
        self.__balance=balance


    def get_Balance(self):   # getter method
        return self.__balance
    

obj= AtmMachine(1000)
obj.__balance=500 #Encapsulation not change the value 
print(obj.get_Balance())