# one class use in another class, relation between two classes


class person:
    def __init__(self, name, age, address):
        self.name=name
        self.age=age
        self.address=address

    def information(self):
        print(f'this is {self.name}, age is : {self.age} and address is :{self.address.city}, {self.address.road}, {self.address.house}')


class Adderess:
    def __init__(self, city, road,house):
        self.city=city
        self.road=road
        self.house=house







address=Adderess('rajshahi',3,12)
obj=person('ashik',17,address)
obj.information()