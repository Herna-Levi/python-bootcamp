total = 0
running = True
while running:
    command = input("Provide command: ")

    if command == "add":
       add = int(input("What is the number?")) # TODO: Ask for number
       total += add    # TODO: Add that number to the total
       print(total)# TODO: Print the current total
       pass
    if command == "sub":
        sub = int(input("What is the number?"))# TODO: Ask for number
        total -= sub # TODO: Add that number to the total
        print(total)# TODO: Print the current total
        pass
    elif command == "Exit":
        running = False
