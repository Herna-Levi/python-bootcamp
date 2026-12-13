# TODO: Fill in the details of the items you plan to buy
wishlist= [
    {
        'Name': 'Smartphone',
        'Info': 'Latest model smartphone',
        'Price': 70_000.00,
        'Stock': 25,
        'Variation': "BrandNew"
    },
    {
        'Name': 'Wireless Headphones',
        'Info': 'Noise-canceling headphones',
        'Price': 10_000.00,
        'Stock': 50,
        'Variation': "Small"
    },
]

# TODO: Print the item details in the following format (for each item):
"""
Order:
	Name: item name
	Info: item info
	...
"""

for order in wishlist:
    print("Order:")

    for key, value in order.items():
        print(f"{key}: {value}")


    print()