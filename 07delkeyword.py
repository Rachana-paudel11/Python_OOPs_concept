
#del: used to delete objecr properties or object itself

class student:
    def init(self, name):
        self.name = name
        
s1 = student("John")
s2 = student("doe")
print(s1)
print(s2.name)
del s1 #delete object itself
del s2.name #deleting object property