class IOSstring:
    def __init__(self):
        self.str1="" 
    def inp(self):
        self.str1=input("input a string: ")
    def printstring(self):
        print("Results: ",self.str1.upper())

str1=IOSstring()
str1.inp()
str1.printstring()