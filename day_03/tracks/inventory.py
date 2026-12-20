# Track: Inventory Management System
# Build every part in this one file.
from abc import ABC, abstractmethod
from guizero



# Product
# TODO: Product(product_code, name, stock=0) stores all three values
# TODO: restock(quantity) adds to stock
# TODO: sell(quantity) takes from stock
# TODO: rename(new_name) raises ValueError for a blank name, then saves the stripped name
# TODO: __str__ returns "P001 Keyboard (10)"


class Product(ABC):
    def __init__(self, product_code,name,stocks):
        self._product_code = product_code
        self._name = name
        self._stocks = stocks


    def restock(self,amount):
        if amount <= 0:
            raise NegativeInput()
        self._stocks += amount


    def sell(self,amount):
        if amount > self._stocks:
            raise InsufficientStockError()
        elif amount <= 0:
            raise NegativeInput()
        self._stocks -= amount

    def rename(self,new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def __str__(self):
        return f"{self._product_code} {self._name} {self._stocks}"


    def calculate_delivery_fee(ABC):
        raise NotImplementedError()


class InsufficientStockError (Exception):
    pass

class NegativeInput (Exception):
    pass



class PhysicalProduct(Product):
    def __init__(self,product_code,name,stocks,weight = 1):
        super().__init__(product_code,name,stocks)
        self._weight = weight

    def calculate_delivery_fee(self):
       calculate_delivery_fee = 50 + 20 * self._weight * self._stocks
       return calculate_delivery_fee


class DigitalProduct(Product):
    def calculate_delivery_fee(self):
       return 0



keyboard = Product("P001","Keyboard",50)  # TODO: Product("P001", "Keyboard", 10)
mouse = Product("P002","Mouse",2)  # TODO: Product("P001", "Keyboard", 10)


keyboard.sell(3)
keyboard.restock(5)
keyboard.rename("Mech Keyboard")

print(keyboard)
print(mouse)



