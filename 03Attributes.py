#Attributes: variables those are used inside class
#Attributes represents the property of any class
class Student:
    #Class Attributes: when property is same for each object 
    #class attributes has only one memory location.
    college_name = "XYZ college"
    
    #higher predecent goes for object attributes
    name = "anonymous" #class attributes
    
    def __init__(self, name,marks):
        #Instance Attributes: used when property is different for each (e.g. each student have different name)
        #instance attributes creates memory location as per oobject
        self.name = name #instance/ object attributes
        self.marks = marks
        
std1 = Student("John", 97)
print(std1.name)

std2 = Student("Doe", 45)
print(std2.name)