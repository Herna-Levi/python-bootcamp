banned_words = ("moist", "break", "raise")

# TODO: Ask the user for a word
# TODO: If the word is in banned_words, say "Banned"

banned_word = input("Enter a word: ")

if banned_word in banned_words:
   print("Banned")

else:
    print("Not banned")
