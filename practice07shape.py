# Write a Python program to create a class that represents a shape. Include methods to calculate its area and perimeter. Implement subclasses for different shapes like circle, triangle, and square.

import math
class shape:
    def calculate_area(self):
        pass
    def calculate_perimeter(self):
        pass
    
class circle(shape):
    def __init__(self, radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * (self.radius **2)
    def calculate_perimeter(self):
        return 2*math.pi*self.radius
   
class rectangle(shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def calculate_area(self):
        return self.length * self.breadth
    def calculate_perimeter(self):
        return 2*(self.length + self.breadth)

class square(shape):
    def __init__(self, length):
        self.length = length
    def calculate_area(self):
        return self.length ** 2
    def calculate_perimeter(self):
        return 4*self.length

class triangle(shape):
    def __init__(self, length, base, height):
        self.length = length
        self.base = base
        self.height = height
    def calculate_area(self):
        return 0.5 * self.height * self.base
    def calculate_perimeter(self):
        return (self.height + self.length + self.base)
    
c1 = circle(14)
print(c1.calculate_area())

r1 = rectangle(6 , 7)
print(r1.calculate_area())

t1 = triangle(2,3,4)
print(t1.calculate_perimeter())