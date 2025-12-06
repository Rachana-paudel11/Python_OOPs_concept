#Static method: methods ehoch don't use self parameter
# Work at class level

class Student:
    @staticmethod #Decorators: used to create static method
    def college():
        print("XYZ college")
        
std1 = Student()
std1.college()