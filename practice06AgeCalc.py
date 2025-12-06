#Write a Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age.
from datetime import date
class Person:
    def __init__(self, name, country,DOB):
        self.name = name
        self.country = country
        self.DOB = DOB
        
    def CalcAge(self):
        today = date.today()
        age = today.year - self.DOB.year
        if  (today.month, today.day)< (self.DOB.month, self.DOB.day):
            age -= 1
        return age
    
p1 = Person("John", "Nepal", date(2004, 11, 2))
print(f"Name: {p1.name}")
print(f'DOB: {p1.DOB}')
print(f"Age: {p1.CalcAge()}")