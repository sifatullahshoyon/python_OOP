from math import pi
class Shape:
    def __init__(self, name) -> None:
        self.name = name
    
class Ractangle(Shape):
    def __init__(self, name, length, width) -> None:
        self.length = length
        self.width = width
        super().__init__(name)

    def area(self):
        return self.lenth * self.width

class Circle(Shape):
    def __init__(self, name, radius):
        self.radius = radius
        super().__init__(name)
    
    def area(self):
        return pi * self.radius * self.radius