def count_vowels(s):
    vowels = "aeiou"
    count = 0

    for char in s.lower():
        if char in vowels:
            count += 1

    return count


# Examples
print(count_vowels("Hello World"))
print(count_vowels("PYTHON"))
print(count_vowels("gym"))
