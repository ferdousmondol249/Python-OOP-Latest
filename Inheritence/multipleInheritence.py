class Father:


    def __init__(self, name):
        self.name=name


class Mother:
    def __init__(self, age):
        self.age=age


class Child(Father, Mother):


    def __init__(self, name, age):
        Father.__init__(self,name)
        Mother.__init__(self,age)

    def display(self):
        print(f" this is {self.name}, age is : {self.age}")
        
child= Child('ashik',34)
child.display()