# property decorator:  we use @property decorator on any method in the class to use thr method as a property

class Student:
    def __init__(self, chem, phy, math):
        self.chem = chem
        self.phy = phy
        self.math = math
    
    ''' 
    # method to calculate percentage
    
    def calc_percentage(self):
        self.percentage =  str((self.chem + self.phy + self.math)/3)+ "%"
        return self.percentage
    '''
    
    @property
    def percentage(self): #using method as a property
        return  str((self.chem + self.phy + self.math)/3)+ "%"

        
stud1 = Student(89, 45, 67)
# print(stud1.calc_percentage())

#changing chemistry marks
stud1.chem = 80
#now calling method as property
print(stud1.percentage)

