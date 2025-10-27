# common part is make in one class and extends this into another class


class Authentication:


    def __init__(self, email, password):
        self.email=email
        self.password=password



class User(Authentication):

    def __init__(self, name, email, password):
        self.name=name
        super().__init__(email, password)

    def display(self):
        print(f"name:{self.name}, email {self.email}, password {self.password}")


class Admin(Authentication):
    def __init__(self,name, email,password):
        self.name=name
        super().__init__(email, password)


    def display(self):
        print(f"name:{self.name}, email {self.email}, password {self.password}")



obj=User('ashik','ferdousmondol249@gmail.com','1234')

obj.display()


obj1= Admin('ashik','ashik249@gmail.com','1234')

obj1.display()