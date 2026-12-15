'''
Title: Quick Sort
Description: Sort an array in ascending order by partitioning it around a pivot and
recursively sorting the elements on both sides of the pivot.

test Cases:
    # nums = [4, 6, 2, 5, 7, 9, 1, 3] -> [1, 2, 3, 4, 5, 6, 7, 9]
    # nums = [3, 1, 2] -> [1, 2, 3]
    # nums = [1, 2, 3, 4] -> [1, 2, 3, 4]

Approaches:
1. Quick Sort:
    - Select a random pivot and place it at the start.
    - Partition elements smaller than or equal to the pivot on the left.
    - Place the pivot at its final sorted position.
    - Recursively apply Quick Sort to the left and right subarrays.
'''

import random

class Quick:
    # Function to partition the array
    def partition(self, arr, low, high):
        # Choosing a random index between low and high
        randomIndex = low + random.randint(0, high - low)
        # Swap the random element with the first element
        arr[low], arr[randomIndex] = arr[randomIndex], arr[low]

        # Now choosing arr[low] as the pivot after the swap
        pivot = arr[low]
        # Starting index for left subarray
        i = low
        # Starting index for right subarray
        j = high

        while i < j:
            # Move i to the right until we find an element greater than the pivot
            while arr[i] <= pivot and i <= high - 1:
                i += 1
            # Move j to the left until we find an element smaller than the pivot
            while arr[j] > pivot and j >= low + 1:
                j -= 1
            # Swap elements at i and j if i is still less than j
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]

        # Pivot placed in correct position
        arr[low], arr[j] = arr[j], arr[low]
        return j

    # Helper Function to perform the recursive quick sort
    def quickSortHelper(self, arr, low, high):
        # Base case: If the array has one or no elements, it's already sorted
        if low < high:
            # Get the partition index
            pIndex = self.partition(arr, low, high)
            # Sort the left subarray
            self.quickSortHelper(arr, low, pIndex - 1)
            # Sort the right subarray
            self.quickSortHelper(arr, pIndex + 1, high)

    # Function to perform quick sort on given array
    def quickSort(self, nums):
        # Get the size of array
        n = len(nums)

        # Perform quick sort
        self.quickSortHelper(nums, 0, n - 1)

        # Return sorted array
        return nums


if __name__ == "__main__":
    arr = [4, 6, 2, 5, 7, 9, 1, 3]
    n = len(arr)

    print("Before Sorting Array: ")
    for i in range(n):
        print(arr[i], end=" ")
    print()

    # Create an instance of Solution class
    solution = Quick()

    # Function call to sort the array using quick sort
    sortedArr = solution.quickSort(arr)

    print("After QuickSort Sorting Array: ")
    for i in range(n):
        print(sortedArr[i], end=" ")
    print()

'''
Complexity Analysis:  
Time Complexity: O(N*logN), where N = size of the array. At each step, we divide the whole array, which takes logN steps, and n steps are taken for the partition() function, so overall time complexity will be N*logN.

The following recurrence relation can be written for Quick sort:

F(n) = F(k) + F(n-1-k)

Here, k is the number of elements smaller or equal to the pivot and n-1-k denotes elements greater than the pivot.

There can be 2 cases:

Worst Case: This case occurs when the pivot is the greatest or smallest element of the array. If the partition is done and the last element is the pivot, then the worst case would be either in the increasing order of the array or in the decreasing order of the array.

Recurrence:

F(n) = F(0) + F(n-1) or F(n) = F(n-1) + F(0)

Worst Case Time Complexity: O(n2)

Best Case: This case occurs when the pivot is the middle element or near to middle element of the array.

Recurrence:

F(n) = 2F(n/2)

Time Complexity for the best and average case: O(N*logN)

Space Complexity: O(1) + O(N) auxiliary stack space, where N = size of the array.
'''