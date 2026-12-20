# TODO: Rename the class, its attributes, and its methods so they say what they do
# TODO: Format the code the PEP 8 way: spaces, blank lines, one statement per line
# TODO: Add a class docstring and type hints to every method
# Keep the behavior: the last line must still print "Mouse: 23 left"

number = "Mouse"
quantity = 25

class Product:
    def __init__(self,number,quantity,q):
        self.number = number
        self.quantity = quantity


    def add(self,x):
        self.quantity +=x

    def remove(self,x):
        if x >self.quantity:
            raise ValueError("Not enough")
        self.quantity -=x

    def delivery (self):
        return self.number +": "+str(self.quantity) + " left"


print = Product("Mouse",25)
print.add(3)
print.remove(5)
print(p.delivery())
