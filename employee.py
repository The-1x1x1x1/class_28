class Employee:
    def __init__(self):
        print(">employee created")
    def __del__(self):
        print(">Destructor Called.")
def createobj():
    print("Making object...")
    obj=Employee()
    print("Function end...")
    return obj

print("Calling createobj() function...")
obj=createobj()
print(">Program end.")