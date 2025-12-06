#Inheritance: when one class(child/derived) derives the properties amd methoss of another clasS(PARENT/base)

'''
 Three types of inheritance:
    1. single level inheritance
    2. Multi level inheritance
    3. Multiple inheritance
    
'''

#single inheritance : one base and one child

class car: #base class
    year = 2023
    @staticmethod
    def start():
        print("Car started..")
    
class ToyotaCar(car): #inherited class
    def __init__(self, color):
        self.color = color
    
    
car1 = ToyotaCar("red")
print(car1.start())
print(car1.color)

#Multi-level inheritance : one base and multiple child (Grandparent → Parent → Child)

class Animal: #Grandparent class
    def eat(self):
        print("They need to eat for survival.")
        
class Mammal(Animal): #parent class
        def birth(self):
            print("They give birth to the baby.")
class Dog(Mammal): #child class
    def bark(self):
        print("DOg says woof woof.")

dog1 = Dog()
dog1.bark() #from animal class
dog1.eat() #from mammal class
dog1.birth() #from dog class


#Multiple class: multiple base and single child
class Engine:
    def engine(self):
        print("ENgine: 1200cc, petrol")
    
    
class Wheel:    
    def wheels(self):
        print("Wheels: 4 wheel")
    
    
class car(Engine, Wheel):
    def car(self):
        print("Car: Toyota 2024 Model")
    
car1 = car()
car1.engine()
car1.wheels()
car1.car()
