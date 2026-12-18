

'''
Title: Search in a Rotated Sorted Array
Description: Given a rotated sorted array with distinct values and a target, return the target's index or -1 if it is absent.

test Cases:
    # nums = [7, 8, 9, 1, 2, 3, 4, 5, 6], target = 1 -> 3
    # nums = [7, 8, 9, 1, 2, 3, 4, 5, 6], target = 4 -> 6
    # nums = [7, 8, 9, 1, 2, 3, 4, 5, 6], target = 10 -> -1
    # Edge case: nums = [1], target = 1 -> 0

Approaches:
1. Linear Search:
    - Check each element until the target is found or the array ends.
2. Modified Binary Search:
    - Identify which half is sorted.
    - Keep the half that could contain the target and discard the other half.
'''

class LinearSearch:
    # Function to search for the target element in the array
    def search(self, nums, target):
        # Get the size of the array
        n = len(nums)

        # Loop through the array to find the target element
        for i in range(n):
            # Check if the current element is the target
            if nums[i] == target:
                # Return the index if the target is found
                return i

        # Return -1 if the target is not found
        return -1

if __name__ == "__main__":
    nums = [4, 5, 6, 7, 0, 1, 2]
    target = 0

    # Create an instance of the LinearSearch class
    sol = LinearSearch()
    
    # Function call to search for the target element
    result = sol.search(nums, target)

    if result == -1:
        print("LinearSearch - Target is not present.")
    else:
        print("LinearSearch - The index is:", result)


'''Complexity Analysis: 
Time Complexity: O(N), N = size of the given array. Since we have to iterate through the entire array to check if the target is present in the array.

Space Complexity: O(1), as we have not used any extra data structures. This makes space complexity, even in the worst case, O(1).'''


class BinarySearch:
    # Function to search for the target element in a rotated sorted array
    def search(self, nums, target):
        low, high = 0, len(nums) - 1

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # Check if mid points to the target
            if nums[mid] == target:
                return mid

            # Check if the left part is sorted
            if nums[low] <= nums[mid]:
                if nums[low] <= target <= nums[mid]:
                    # Target exists in the left sorted part
                    high = mid - 1
                else:
                    # Target does not exist in the left sorted part
                    low = mid + 1
            else:
                # Check if the right part is sorted
                if nums[mid] <= target <= nums[high]:
                    # Target exists in the right sorted part
                    low = mid + 1
                else:
                    # Target does not exist in the right sorted part
                    high = mid - 1

        # If target is not found
        return -1

if __name__ == "__main__":
    nums = [7, 8, 9, 1, 2, 3, 4, 5, 6]
    target = 1

    # Create an instance of the BinarySearch class
    sol = BinarySearch()

    # Function call to search for the target element
    result = sol.search(nums, target)

    if result == -1:
        print("BinarySearch - Target is not present.")
    else:
        print("BinarySearch - The index is:", result)

'''Complexity Analysis: 
Time Complexity: O(logN), as the search space is reduced logarithmically, where N is the size of the given array.

Space Complexity: O(1), not using any extra data structure.'''