""" Python Program: Bubble Sort()
>>> Bubble Sort is a simple sorting algorithm that repeatedly compares two adjacent elements and swaps them if they are in the wrong order."""

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):   # Outer loop: number of passes
        swapped = False  # Initially, no swapping happened

        for j in range(0, n - i - 1):  # Inner loop: compare elements
            if arr[j] > arr[j+1]:      # Check if left > right
                # swap two numbers
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        
        # If no swaps occurred, array is already sorted
        if not swapped:
            break

    return arr

arr = [5, 3, 8, 4, 2]

print(bubble_sort(arr))