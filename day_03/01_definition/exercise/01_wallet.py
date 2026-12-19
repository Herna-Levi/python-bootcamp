# TODO: Define a Wallet class
# TODO: Give it an amount attribute that starts at initial_amount (default 0)

class Wallet:
    def __init__(self,initial_amount = 0):
        self.amount = initial_amount


transport_wallet= Wallet(500) # TODO: Create a Wallet with 500

print("Transport Budget:", transport_wallet.amount)




food_wallet = Wallet()  # TODO: Create a Wallet with nothing in it

# TODO: Add 300 to the food wallet's amount
food_wallet.amount += 300
print("Food Budget:", food_wallet.amount)


physical_product = PhysicalProduct("P003","Keyboard",3)
print(physical_product)