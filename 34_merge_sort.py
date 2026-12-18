'''
Title: Merge Sort
Description: Sort an array by recursively dividing it into halves and merging the sorted halves.

test Cases:
    # nums = [9, 4, 7, 6, 3, 1, 5] -> [1, 3, 4, 5, 6, 7, 9]
    # nums = [5, 2, 8, 1, 3] -> [1, 2, 3, 5, 8]
    # Edge case: nums = [1] -> [1]

Approaches:
1. Merge Sort:
    - Divide the array into left and right halves recursively.
    - Continue until each subarray has one element.
    - Merge the sorted halves using a temporary array.
    - Copy the merged elements back into the original array.
'''

class MergeSort:
    # Function to merge two sorted halves of the array
    def merge(self, arr, low, mid, high):
        # Temporary array to store merged elements
        temp = []
        left = low
        right = mid + 1

        # Loop until subarrays are exhausted
        while left <= mid and right <= high:
            # Compare left and right elements
            if arr[left] <= arr[right]:
                # Add left element to temp
                temp.append(arr[left])
                # Move left pointer
                left += 1
            else:
                # Add right element to temp
                temp.append(arr[right])
                # Move right pointer
                right += 1

        # Adding the remaining elements of left half
        while left <= mid:
            temp.append(arr[left])
            left += 1

        # Adding the remaining elements of right half
        while right <= high:
            temp.append(arr[right])
            right += 1

        # Transferring the sorted elements to arr
        for i in range(low, high + 1):
            arr[i] = temp[i - low]

    # Helper function to perform merge sort from low to high
    def mergeSortHelper(self, arr, low, high):
        # Base case: if the array has only one element
        if low >= high:
            return
        
        # Find the middle index
        mid = (low + high) // 2
        # Recursively sort the left half
        self.mergeSortHelper(arr, low, mid)
        # Recursively sort the right half
        self.mergeSortHelper(arr, mid + 1, high)
        # Merge the sorted halves
        self.merge(arr, low, mid, high)

    # Function to perform merge sort on the given array
    def mergeSort(self, nums):
        n = len(nums) # Size of array
        
        # Perform Merge sort on the whole array
        self.mergeSortHelper(nums, 0, n - 1)
        
        # Return the sorted array
        return nums


if __name__ == "__main__":
    arr = [9, 4, 7, 6, 3, 1, 5]
    n = len(arr)

    print("Before Sorting Array: ")
    for i in range(n):
        print(arr[i], end=" ")
    print()

    # Create an instance of the Solution class
    sol = MergeSort()
    # Function call to sort the array
    sortedArr = sol.mergeSort(arr)

    print("After MergeSort Sorting Array: ")
    for i in range(n):
        print(sortedArr[i], end=" ")
    print()

'''
Complexity Analysis:  
Time Complexity: O(nlogn). At each step, we divide the whole array, which takes logn steps, and we assume n steps are taken to sort the array. So, the overall time complexity is nlogn.

Space Complexity: O(n). We are using a temporary array to store elements in sorted order.
'''