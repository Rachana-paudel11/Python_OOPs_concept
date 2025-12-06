'''
    qs 2:
    Define a Employee class with attributes role, department and salary. This class has a showDetails() method
    
    Create an Engineer class that inherits properties from Employee & has additional attributes and name and age
'''
class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary
        
    def showDetails(self):
        print(f"Role: {self.role}")
        print(f"Department: {self.department}")
        print(f"Salary: {self.salary}")
        
class Engineer(Employee):
    def __init__(self, name , age):
        self.name = name
        self.age = age 
        super().__init__("Engineer", "IT", "760000")

emp1 = Employee("HR", "IT", 700000)
emp1.showDetails()

eng1 = Engineer('John', 45)