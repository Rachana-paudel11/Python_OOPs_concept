#Polymorphism: Operator Overloading
'''
    when same operator is allowed to have many form according to the context
    example 1:
    print(1 + 2) #addition
    print("john" + " Doe") #concatenate
    print([1,2,3] + [4, 5,6]) #merge
'''

#Operator overloading in class/ object level
class Complex:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary
    
    def showNumber(self):
        print(self.real, "i +", self.imaginary, "j")
        
    #dunder function
    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.imaginary + num2.imaginary
        return (Complex(newReal,newImg))
    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.imaginary - num2.imaginary
        return (Complex(newReal,newImg))
    
    #without dunder function
    def add(self, num2):
        newReal = self.real + num2.real
        newImg = self.imaginary + num2.imaginary
        return (Complex(newReal,newImg))

num1 = Complex(4, 5)
num1.showNumber()

num2 = Complex(2, 3)
num2.showNumber()

afterAdd = num1.add(num2)
print(f"{afterAdd.showNumber()}")

dunderadd = num1 + num2 #operator overloading where logic have defined
dunderadd.showNumber()

dundersub = num1 - num2 #operator overloading where logic have defined
dundersub.showNumber()