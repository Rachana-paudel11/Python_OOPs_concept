# Create student class that takes name and amrks of three subjects as arguments in constructor. Then create a method to print the average.

class Student: 
    def __init__(self, name, sub1, sub2, sub3):
        self.name = name
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3
        
    def average(self):
        avg = (self.sub1+self.sub2+self.sub3)/3
        print(f"Name: {self.name}\nAverage marks: {avg}\n")
    
std1 = Student("Ben", 45, 67, 68) 
std1.average()   

std2 = Student("Rachel", 56, 67, 72)    
std2.average() 