from random import choice
from random import randint

def create_deck(deck):
    """TODO: Return a list of 52 strings containing a standard deck"""
    ranks = ('A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K')
    suits = ("Hearts", "Diamonds", "Clubs", "Spades")
    cards = []

    for suit in suits:
        for rank in ranks:
            card = f"{rank} of {suit}"
            cards.append(card)

    return cards

def draw_top(deck):
    """TODO: Remove and return one card from the start of the deck"""
    card = deck.pop(-1)
    return card

def draw_bottom(deck):
    """TODO: Remove and return one card from the end of the deck"""
    card = deck.pop(1)
    return card

def draw_random(deck):
    """TODO: Remove and return one random card from the deck"""
    card = choice(deck)
    return card

def show(deck):
    """TODO: Print all cards in deck"""
    current_deck = deck
    print(current_deck)

def add_top(deck, other):
    """Challenge: TODO: Add cards in other to the first parts of deck"""


def add_bottom(deck, other):
    """Challenge: TODO: Add cards in other to the last parts of deck"""


def add_random(deck, other):
    """Challenge: TODO: Add cards in other randomly to deck"""


def load(filename) -> list[str]:
    """Challenge: TODO: Returns a list of cards loaded from a file"""


def save(deck, filename):
    """Challenge: TODO: Saves a list of cards into a file (retrievable with load)"""

