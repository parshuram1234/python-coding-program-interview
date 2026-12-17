""" Python Program: Remove duplicates from a list.
>>> Removing duplicates means eliminating repeated elements from a list while keeping only unique elements."""

def remove_duplicates(arr):

    result = []   # Stores unique numbers
    seen = set()  # Remembers numbers we have already seen

    for num in arr:
        if num not in seen:
            result.append(num)
            seen.add(num)

    return result

arr = [1, 2, 3, 2, 4, 1, 5, 3]
unique_numbers = remove_duplicates(arr)
print("Remove duplicates:", unique_numbers)