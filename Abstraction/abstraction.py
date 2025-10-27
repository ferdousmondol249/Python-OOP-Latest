from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass 
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        
        return 3.1416 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


c = Circle(5)
s = Square(4)
print(c.area())  # 78.54
print(s.area())  # 16
