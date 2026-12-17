""" Python Program: Merge two lists.
>>> Merging two lists means combining all the elements of two separate lists into a single list."""

def merge_two_lists(list1, list2):
    merged = []

    for num in list1:
        merged.append(num)

    for num in list2:
        merged.append(num)

    return merged

list1 = [10, 20, 30]
list2 = [40, 50, 60]
print("Merged list:", merge_two_lists(list1, list2))