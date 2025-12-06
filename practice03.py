'''
    qs 1. Define  a circle class to create a circle with radius r using the constructor
    Define an Area() method of the class which calculates the area of thr circle.
    Define a perimeter() method of the class which allows you to calculate  the perimeter of the circle
    
'''

class Circle:
    def __init__(self, radius):
        self.radius = radius
        
    def Area(self):
        return (22/7) * self.radius ** 2
    def Perimeter(self):
        return 2 * (22/7) * self.radius
c1 = Circle(7)
print(c1.Area())
print(c1.Perimeter())