# Expected password (you can change the value)
from operator import ifloordiv
from selectors import SelectSelector

correct_password = "pass"

# Enter user password
password_input = input("Please provide password: ")

# TODO: Notify user if password is valid
if password_input == correct_password:
    print("Access granted")
else:
    print("Access denied")


