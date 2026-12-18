""" Python program: Two Sum Problem
Two Sum is a Python coding problem where we are given a list of integers (nums) and a target value (target)
"""

def two_sum(nums, target):
    # Create an empty dictionary to store numbers and their indexes
    seen = {}

    # Iterate through the list and get both index (i) and number (num)
    for i, num in enumerate(nums):
         # Calculate the complement
        complement = target - num

        # Check whether the complement already exists in the dictionary
        if complement in seen:
            # Return the index of the complement and current index
            return [seen[complement], i]

        # Store the current number as key and its index as value
        seen[num] = i

    # If no matching pair is found, return an empty list
    return []

nums = [2, 7, 11, 15]
target = 9

print(two_sum(nums, target))