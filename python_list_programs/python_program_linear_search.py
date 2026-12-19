""" Python Program: Linear Search
>>> Linear Search is a searching algorithm that checks each element of an array or list one by one 
until the target element is found or the list ends."""

def linear_search(arr, target):

    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return index if element is found

    return -1  # Return -1 if element is not found

arr = [10, 20, 30, 40, 50]
target = 30

result = linear_search(arr, target)
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")