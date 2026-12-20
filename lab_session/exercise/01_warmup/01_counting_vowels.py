def count_vowels(text) ->int:
    """Return the number of vowels (a, e, i, o, u) in text, in either case"""
    vowels = ["a", "e", "i", "o", "u"]
    count = 0

    for value in text.lower():
        if value in vowels:
            count += 1

    return count


print(count_vowels("hello"))  # 2
print(count_vowels("PYTHON"))  # 1
print(count_vowels("rhythm"))  # 0
print(count_vowels("herna"))
print(count_vowels("germany"))
print(count_vowels("switzerland"))