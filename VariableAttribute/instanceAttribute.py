class Person:
    def __init__(self, name, age, phone=None):
        self.name=name
        self.age=age
        self.phone=phone



Obj= Person('alex',25,'2343345')
Obj.phone=None
print(Obj.phone)# mutable and obj.name is called instance attribute
print(Obj.name)
print(Obj.age)