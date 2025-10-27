class Person:
    country='Bangladesh'


    def __init__(self, name, age, address):
        self.name=name
        self.age=age
        self.address=address

obj1= Person('ashik',17,'dhaka')
obj2= Person('himel',17,'dhaka')
print(obj1.country)
print(obj2.country)
print(Person.country)
Person.country='india'
print(obj1.country)
print(obj2.country)
print(Person.country)