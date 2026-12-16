""" Python Program: Find the Most Frequent Character in a String.
>>> The most frequent character in a string is the character that appears the highest number of times."""

def most_frequent_character(s):

    char_count_frequency = {}

    # Step 1: Count frequency of each character
    for char in s:
        if char in char_count_frequency:
            char_count_frequency[char] += 1
        else:
            char_count_frequency[char] = 1

    # Step 2: Find the character with maximum frequency
    max_char = ""
    max_count = 0

    for char, count in char_count_frequency.items():
        if count > max_count:
            max_char = char
            max_count = count

    return max_char, max_count

text = "hello"

print(most_frequent_character(text))