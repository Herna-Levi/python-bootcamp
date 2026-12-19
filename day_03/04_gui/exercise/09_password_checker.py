from guizero import App, Box, PushButton, Text, TextBox

CORRECT_PASSWORD = "pass"


def check_password():
   if password_box.value == CORRECT_PASSWORD:
       result.value = "Access granted"

   else:
       result.value = "Access denied"


app = App(title="Password Checker", width=300, height=160)

Text(app, text="Enter your password")
password_box = TextBox(app, hide_text=True)
push_button = PushButton(app, text="Submit", command=check_password)
result = Text(app, text="")

app.display()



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


