""" Python Program: Check whether two strings are anagrams.
>>> Two strings are called anagrams if they contain exactly the same characters with the same frequency,
but the order of characters can be different."""

def is_anagram(str1, str2):
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()

    # If lengths are different, they cannot be anagrams
    if len(str1) != len(str2):
        return False

    char_count = {}

    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1

    # Decrease count using second string
    for char in str2:
        if char not in char_count:
            return False
        
        char_count[char] -= 1

        if char_count[char] < 0:
            return False

    return True

str1 = "listen"
str2 = "silent"

if is_anagram(str1, str2):
    print("Both string are anagrams")
else:
    print("Not a anagram")