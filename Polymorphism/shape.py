# making one interface like to boylar plate then make class for each shape


import math

class Shape:



    def area(self):
        pass
    def circumference(self):
        pass



class Triangle(Shape):

    def __init__(self, base, height):
        self.base=base
        self.height=height

    def area(self):
        return 0.5* self.base * self.height
    
    def circumference(self):
        
        return self.base+self.height+ math.sqrt(self.base**2+self.height**2)
    

class Circle(Shape):

    def __init__(self, radius):
        self.radius= radius

    def area(self):
        return math.pi*self.radius**2
    
    def circumference(self):
        return 2*math.pi*self.radius
    

def PolymorphismFunction(shape):
    print(shape.area())
    print(shape.circumference())



triangle= Triangle(4,5)
circle= Circle(5)

PolymorphismFunction(triangle)
PolymorphismFunction(circle)