'''
constructor : function which is executed when object is created
It is automatically created in python while creating class. 

'''
class Student:
    name = "John"
    # default constructors: if not created, python will create by default
    def __init__(self):
        pass
    
    #Parametarized Constructors
    def __init__(self, fullname): #constructor always take self as a parameter
        ''' 'self' is a reference of object call.'''
        self.name = fullname
        print(self) #reference of std1 object, it shows memory address of object
        print("Adding new record in student database..")
        
std1 = Student("John")
print(std1.name)
print(std1) #it shows memory address of object
    
std2 = Student("Doe")
print(std2.name)
print(std2) #it shows memory address of object
    