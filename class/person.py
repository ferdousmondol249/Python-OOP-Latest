# class Person:
#     def __init__(self, name, age, address):
#         self.name=name
#         self.age=age
#         self.address=address
#         print('construction  is called first in oop')

#     def information(self):
#         print(f'this is {self.name}, age is : {self.age} and address is :{self.address}')

#     def valid(self):
#         if self.age<18:
#             print(f'Dear {self.name} please wait for complete your age')
#         else:
#             print(f'welcome to 18 industry {self.name}')


#     def checkAge(self):
#         if self.age<18:
#             print(f' Dear {self.name} you are now capable to marry')
#         else:
#             print(f' Dear {self.name} please wait for your Uni')


# person= Person('ashik',17,'dhaka')#without call of constructor it auto call, super power of constructor


# person.information()
# person.valid()

# P1= Person('Nishat', 25, 'College Mor')
# P1.information()
# P1.checkAge()



class MyClass:
    def __init__(self):
        self.display()
    
    def display(self):
        print('Hello World')
        
obj= MyClass()