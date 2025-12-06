#super(): used to access method inside child class.
'''
1. mainly use in inheritance 
2. run parent class __init__()
3. run parent class functions
'''

class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
        
    def start(self):
        print("VEhicle started")
        
class Car(Vehicle):
    def __init__(self, name,vehicle_type):
        super().__init__(vehicle_type)
        self.name = name
car1 = Car("Toyota", "Electric")
print(f"Car name: {car1.name}")
print(f"Vehicle type: {car1.vehicle_type}")