

'''
Title: Search in a Rotated Sorted Array with Duplicates
Description: Given a rotated sorted array that may contain duplicates and a target k, return whether k is present.

test Cases:
    # nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6], k = 3 -> True
    # nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6], k = 9 -> False
    # Edge case: nums = [3, 3, 3, 3], k = 3 -> True

Approaches:
1. Linear Search:
    - Check each element for k.
2. Modified Binary Search:
    - Identify a sorted half and decide whether k can lie within it.
    - When the low, middle, and high values are equal, shrink both ends to handle ambiguity.
'''

class BruteForce:
    # Function to search for the target element in a rotated sorted array
    def searchInARotatedSortedArrayII(self, nums, k):
        n = len(nums) 
        
        # Traverse the array to find the target element
        for i in range(n):
            # If the current element matches the target, return true
            if nums[i] == k:
                return True
        # If the target is not found, return false
        return False

if __name__ == "__main__":
    nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6] 
    k = 3 

    # Create an instance of the Solution class
    sol = BruteForce()

    # Function call to search for the target element
    result = sol.searchInARotatedSortedArrayII(nums, k)

    if not result:
        print("BruteForce- k is not present.")
    else:
        print("BruteForce- k is present in the array.")

'''
Complexity Analysis: 
Time Complexity:O(N), for iterating through N elements, where N is the size of the given array.

Space Complexity:O(1), not using any extra space to solve this problem.
'''


class Optimized:
    # Function to search for the k element
    # in a rotated sorted array with duplicates
    def searchInARotatedSortedArrayII(self, nums, k):
        n = len(nums)
        low, high = 0, n - 1
        
        # Applying binary search algorithm 
        while low <= high:
            mid = (low + high) // 2

            # Check if mid points to k
            if nums[mid] == k:
                return True

            # Handle duplicates: if nums[low], nums[mid], and nums[high] are equal
            if nums[low] == nums[mid] == nums[high]:
                low += 1
                high -= 1
                continue

            # Check if the left part is sorted
            if nums[low] <= nums[mid]:
                # Eliminate the right part if k exists in the left sorted part
                if nums[low] <= k <= nums[mid]:
                    high = mid - 1
                # Otherwise eliminate the left part
                else:
                    low = mid + 1
            else:
                # If the right part is sorted and k exists in the right sorted part, eliminate the left part
                if nums[mid] <= k <= nums[high]:
                    low = mid + 1
                # Otherwise eliminate the right part
                else:
                    high = mid - 1
        
        # If k is not found
        return False


if __name__ == "__main__":
    nums = [7, 8, 1, 2, 3, 3, 3, 4, 5, 6]
    k = 3 

    # Create an instance of the Optimized class
    sol = Optimized()

    # Function call to search for k
    result = sol.searchInARotatedSortedArrayII(nums, k)

    if not result:
        print("Optimized - k is not present.")
    else:
        print("Optimized - k is present in the array.")

'''Complexity Analysis: 
Time Complexity:O(logN) for the best and average cases. As in the best and average scenarios, the binary search algorithm is primarily used and hence the time complexity is O(logN).
However, in the worst-case scenario, it'll be O(N/2) where all array elements are the same but not the target (e.g., given array = {3, 3, 3, 3, 3, 3, 3}), we continue to reduce the search space by adjusting the low and high pointers until they intersect, which will end up taking O(N/2) time complexity.

Space Complexity:O(1), as we are not using any extra space to solve this problem.'''