# class method decorator
'''
class method is bound to the class and receives the class as an implicit first argument

syntax:
    class class_name:
        attribute1 = ""
        
        @classmethod
        def change(cls, attribute1):
            cls.attribute1 = attribute1
    
    p1 = class_name()        
    p1.change("value")
    print(class_name.attribute) #now "value" will be the actual value for the attribute1
    
    
'''

class Person:
    user = "anonymous"
        
    @classmethod #decorator to make "attributes" class level
    def change(cls, user):
        cls.user = user
            
            
p1 = Person()        
p1.change("Dead") #"Dead" is class-level attribute now
print("class level attribute: ",Person.user)  #can be accessed via class name
print("Intancable attribute: ",p1.user)