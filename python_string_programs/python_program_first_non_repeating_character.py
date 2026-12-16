""" Python Program: Find the character of the First-Non-Repeating Character.
>>> The first non-repeating character in a string is the character that appears exactly once and occurs earliest in the string.."""

def first_non_repeating_char(s):
    char_frequency = {}

    # Step 1: Count the frequency of each character
    for char in s:
        if char in char_frequency:
            char_frequency[char] += 1
        else:
            char_frequency[char] = 1

    # Step 2: Find the first character with frequency 1
    for i in range(len(s)):
        if char_frequency[s[i]] == 1:
            return s[i]

    return None

text = "swiss"

print(first_non_repeating_char(text))