""" Python Program: Check if a string is a palindrome using two-pointer approach
>>> A Palindrome is a string that reads the same forward and backward."""

def is_palindrome(s):
    
    left = 0
    right = len(s) - 1

    while left < right:
        # Compare the left and right characters. 
        if s[left] != s[right]:
            return False

        # Move pointers (If both characters match, move the left pointer forward and the right pointer backward.)
        left += 1
        right -= 1

    return True

text = "madam"
if is_palindrome(text):
    print("Palindrome")
else:
    print("Not a palindrome")