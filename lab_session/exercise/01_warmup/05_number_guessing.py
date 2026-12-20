import random

# TODO: Pick a secret number from 1 to 100 - okay
# TODO: Keep asking "Guess a number from 1 to 100: " until the guess is right
# TODO: Finish with "Got it in 5 tries!"
# TODO: Print "Too low" or "Too high" after a wrong guess
# TODO: Print "Enter a whole number" for anything that isn't one, without counting it


def secret_number(random_number):
    return random_number

def guess_number(number):
    return int(input("Guess a number from 1 to 100: "))

def main():
    tries = 0
    number = secret_number()

    while True:
        guess = guess_number()

        if guess != number:
            tries += 1

            if
                low = True
            else:
                low = False




























"""
Example:
Guess a number from 1 to 100: 50
Too high
Guess a number from 1 to 100: twenty
Enter a whole number
Guess a number from 1 to 100: 25
Too low
Guess a number from 1 to 100: 37
Got it in 3 tries!
"""

# Challenge: Ask "Play again? (y/n): " and keep the best score
