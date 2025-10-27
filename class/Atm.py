class AtmMachine:
    def __init__(self, amount):
        self.pin=1234
        self.amount=amount


    def verify(self):

        user_pin= int(input('enter your pint:'))
        if user_pin== self.pin:
            print('successfully varified')
            return True

        else:
            print('authentication is failed')
            return False

    def addAmount(self, value):
        if self.verify():
            print(f'money {value} added successfully')

            self.amount+=value
        else:
            print('authentication is failed')
    
    def withDraw(self, value):
        if self.verify():
            if value<=self.amount:
                self.amount-=value
                print(f'{value} withdraw successfully, Current Balace is {self.amount}')
            else:
                print('oh no, not enought money guys')
        else:
            print('authentication is failde')

    def currentCapital(self):
        return self.amount


    def Exit(self):
        print('Thanks for servicing')
        exit()


obj= AtmMachine(1000)

while True:
    print('1. Add Money\n2. Withdraw\n3. Current Balance\n4.Exit\n')
    option= int(input('Enter your option:'))

    if option==1:
        value= int(input('Enter the amount that you want to add'))
        obj.addAmount(value)


    elif option==2:
        value= int(input('Enter the amount that you want to withdraw'))
        obj.withDraw(value)

    elif option==3:
        print('Your courrent amount is: ')
        print(obj.currentCapital())
    else:
        obj.Exit()