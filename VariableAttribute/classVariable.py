class Area:
    pi=3.1416

    def __init__(self, radius):
        self.radius=radius
        print(self.area())
        print(self.circumastance())

    def area(self):
        return self.pi*self.radius**2
    
    def circumastance(self):
        return 2*self.pi*self.radius
    
obj= Area(5)
# pi is the class variable

obj.pi=9 # create a new instance attribute but not change the class variable

print(obj.area())
print(obj.circumastance())# area find out using instance variable class variable still 3.14 
print(Area.pi) # 3.14

Area.pi=8 # now class variable is changed
print(Area.pi)# new value show 8


obj.e=1.2
print(obj.e)# new instance attribute can be created outside of the class