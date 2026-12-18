""" Python program: Flatten Nested List Problem
Flatten Nested List is a Python coding problem where we are given a list containing elements and another list inside it.
"""

# Create a nested list
nested = [1, 2, [3, 4, 5], 6, 7]

# Create a new list using list comprehension
new_list = [
    item

    # Iterate through each element in the original list
    for row in nested

    # Check whether row is a list
    for item in (row if isinstance(row, list) else [row])
]

# Print the flattened list
print(new_list)