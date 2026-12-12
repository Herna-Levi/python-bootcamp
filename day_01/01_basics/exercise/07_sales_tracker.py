# Ask the cost and pax or count for three separate items
item_cost_1 = int(input("How much is the cost chocolate?")) # Let the user enter a number
item_count_1 = int(input("How many?"))  # Let the user enter a number
subtotal_1 = item_cost_1 + item_count_1
print(subtotal_1)

item_cost_2 = int(input("How much is the cost icecream?"))  # Let the user enter a number
item_count_2 = int(input("How many?")) # Let the user enter a number
subtotal_2 = item_cost_2 + item_count_2
print(subtotal_2)

item_cost_3 = int(input("How much is the cost butter?"))  # Let the user enter a number
item_count_3 = int(input("How many?"))  # Let the user enter a number
subtotal_3 = item_cost_3 + item_count_3
print(subtotal_3)


# Calculate the total
total = subtotal_1 + subtotal_2 + subtotal_3
print(total)