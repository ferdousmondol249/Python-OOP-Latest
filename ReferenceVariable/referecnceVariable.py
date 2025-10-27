class Person:
    def __init__(self, name,age, address):
        self.name=name
        self.age=age
        self.address=address
    def display(self):
        print(f'this is {self.name} , age is {self.age} and address is {self.address}')


obj=Person('ashik', 17,'Rajshahi')

obj.display()

obj2= obj

obj2.display()


if id(obj==obj2):
    print('both are refered same memory location')

else:
    print('both are not refered same memory location')


obj2.name='Changing name via other Object, Reference by value'
obj.display()
obj2.display()# both are display same name cause obj2 refered obj at same location