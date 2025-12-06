#Private variables or attibutes: used within class only and are not accessible out of the class directly
'''
    __variable_name or __funtion()
'''

# Example1
class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass
        
    #accessing private variable via public function
    def reset_pass(self):
        print(f"Your pass: {self.__acc_pass}")
     
    #private function   
    def __msg(self):
        print("Keep your account safe")
        
    #accesing private function via public function
    def message(self):  
        print(f"{self.__msg()}")
        
acc1 = Account("01203405", "@adsad23")

#Public variable or function can be accessed using object call
print(f"Account Number: {acc1.acc_no}")
# print(f"Account Password: {acc1.__acc_pass}") #this is private variable can't access directly

#accessing private variable using another public function
acc1.reset_pass()
acc1.message()


