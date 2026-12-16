""" Python Program: Find the Longest Word in String.
>>> The Longest Word in a String problem means finding the word that contains the maximum number of characters in a given sentence."""

def longest_word_string(s):

    # Step 1: Split the string into words
    words = s.split()

    # Step 2: Initialize variables
    longest_word = ""

    # Step 3: Iterate through each word
    for word in words:
        # Step 4: Compare word lengths
        if len(word) > len(longest_word):
            longest_word = word

    # Step 5: Return the longest word
    return longest_word

text = "I love python programming"
print(longest_word_string(text))