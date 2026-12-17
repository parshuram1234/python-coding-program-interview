""" Python Program: Find the second-largest number in a list.
>>> The second-largest element is the second-highest distinct number in a list, which is smaller than the largest element."""

def second_largest(arr):

    # Check if the list contains fewer than 2 elements
    if len(arr) < 2:
        return None

    # Initialize largest with negative infinity
    largest = float('-inf')
    second = float('-inf')

    # Iterate through each number in the list
    for num in arr:
        if num > largest:
            # Move the previous largest number to second
            second = largest
            largest = num

        # Check if current number is greater than second
        # and is not equal to largest
        if num > second and num != largest:
            second = num

    # Check if the second largest number was not found
    if second == float('-inf'):
        return None

    return second

arr = [10, 5, 20, 8, -15]

second_largest_num = second_largest(arr)
print("Second Largest Number:", second_largest_num)