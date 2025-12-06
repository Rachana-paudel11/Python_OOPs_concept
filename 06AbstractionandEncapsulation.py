
#Abstraction: hiding the implementations details of a class and showing the essential featuers to the user
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
        
    def start(self):
        #Internak engine logic is hidden
        self.clutch = True
        self.acc = True
        #showing only necessary features
        print("Car started")
        
car1 = Car()
car1.start()

#Encapsulation: wrapping up of dara and function into a single unit(object)