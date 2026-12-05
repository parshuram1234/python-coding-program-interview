""" Python Program: Reverse a string using two-pointer approach
>>> String Reversal means reversing the order of characters in a given string so that the 
last character becomes the first character and the first character becomes the last character."""

def reverse_string(s):
    chars = list(s)

    left = 0
    right = len(s) - 1

    while left < right:
        # Swap characters
        chars[left], chars[right] = chars[right], chars[left]

        # Move pointers
        left += 1
        right -= 1

    return "".join(chars)

text = "python"

result = reverse_string(text)
print("Reversed string:", result)