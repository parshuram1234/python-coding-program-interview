""" Python Program: Find the second-smallest number in a list.
>>> The second-smallest element is the second-lowest distinct number in a list, which is greater than the smallest element."""

def second_smallest(arr):

    # Check if the list contains fewer than 2 elements
    if len(arr) < 2:
        return None

    # Initialize smallest with positive infinity
    smallest = float('inf')
    second = float('inf')

    # Iterate through each number in the list
    for num in arr:
        if num < smallest:
            # Move the previous smallest number to second
            second = smallest
            # Update smallest with the current number
            smallest = num

        # Check if current number is smaller than second
        # and is not equal to smallest
        if num < second and num != smallest:
            second = num

    # Check if second smallest number was not found
    if second == float('inf'):
        # Return None if no second smallest exists
        return None

    return second

arr = [10, 5, 20, 8, 15]

second_smallest_number = second_smallest(arr)
print("Second Smallest Number:", second_smallest_number)