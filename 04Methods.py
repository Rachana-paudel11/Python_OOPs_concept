#Methods: function that belongs to object
class Car:
    
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
    
    #creating method: when method created inside class we must create 'self' parameter
    def welcome(self):
        print("Welcome to the world of cars")
        
    def get_details(self):
        print(f"Car brand: {self.brand}\nCar's color: {self.color}")
        
car1 = Car("BMW", "Red")
car1.welcome()
car1.get_details()