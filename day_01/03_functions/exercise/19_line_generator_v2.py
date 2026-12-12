"""
    TODO: Create a function `line_generator` that has a parameter `number` and prints the following:
	Line 1
	Line 2
	...
	Line number
"""

# TODO: Use the function once

def line_generator(count):
    for i in range(count):
        print(f"Line {i + 1}")


line = int(input("input_line: "))

line_generator(line)