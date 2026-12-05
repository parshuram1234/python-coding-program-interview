""" Python Program: Find the smallest and largest element in a list.
>>> Smallest Element: The smallest element is the element in a list that has the minimum value compared to all other elements.
>>> Largest Element: The largest element is the element in a list that has the maximum value compared to all other elements."""

def find_smallest_largest_element(arr):
    if not arr:
        return None, None

    smallest = arr[0]
    largest = arr[0]

    for num in arr:
        if num < smallest:
            smallest = num

        if num > largest:
            largest = num

    return smallest, largest

arr = [10, 5, 20, 8, 15]
smallest, largest = find_smallest_largest_element(arr)

print("Smallest Element:", smallest)
print("Largest Element:", largest)