class Person:
    def __init__(self, name,age, address):
        self.name=name
        self.age=age
        self.address=address


class Greeting(Person):

    def __init__(self, phone, name, age, address):
        super().__init__(name,age,address)
        self.phone=phone
    def greeting(self):
        print(f'hello {self.name}, your age is {self.age} and address is {self.address} and phone number is {self.phone}')


obj= Greeting('3453647', 'ashik', 27,'123456')
obj.greeting()