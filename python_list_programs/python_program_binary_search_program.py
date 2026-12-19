""" Python Program: Binary Search
>>> Binary Search is an efficient searching algorithm that repeatedly divides a sorted array into two halves to find the target element.
>>> Instead of checking every element one by one, it eliminates half of the remaining search space in each iteration."""

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        middle = (left + right) // 2

        if arr[middle] == target:
            return middle
        
        elif arr[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1

arr = [10, 20, 30, 40, 50, 60, 70]
target = 50

result = binary_search(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")