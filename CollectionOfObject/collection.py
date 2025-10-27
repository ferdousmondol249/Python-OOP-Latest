class Person:
    def __init__(self,name, age, address):
        self.name=name
        self.age=age
        self.address=address


    def display(self):
        print(f"person name: {self.name}", end='\n')
        print(f"person age:{self.age}", end='\n')
        print(f"person address: {self.address}", end="\n")




obj1= Person('ashik', 40, 'Dhaka')
obj2= Person('himel', 30, 'rajshahi')
obj3= Person('jyoti', 28, 'rangpur')


person_list=[obj1, obj2, obj3]


for index, person in enumerate(person_list):
    print(f'{index} person info is: ', end='\n')
    person.display()