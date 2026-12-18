

'''
Title: Search Insert Position
Description: Given a sorted array of distinct integers and a target, return its index if present; otherwise, return the index where it should be inserted to preserve sorted order.

test Cases:
    # nums = [1, 3, 5, 6], target = 5 -> 2
    # nums = [1, 3, 5, 6], target = 2 -> 1
    # nums = [1, 3, 5, 6], target = 7 -> 4
    # Edge case: nums = [], target = 1 -> 0

Approaches:
1. Linear Search:
    - Return the first index whose value is at least the target, or the array length.
2. Binary Search:
    - Find the first index whose value is at least the target.
'''

class BruteForce:
    def searchInsert(self, nums, target):
        # Iterate through the list
        for i in range(len(nums)):
            # If current element is greater than
           # or equal to the target
            if nums[i] >= target:
                # Return the current index
                return i
        # If target is greater than all elements, 
        # return the length of the list
        return len(nums)

nums = [1, 3, 5, 6]
target = 5

# Create an instance of the BruteForce class
sol = BruteForce()

# Find the insertion index
index = sol.searchInsert(nums, target)
print(f"BruteForce - The index is: {index}")

'''
Complexity Analysis: 
Time Complexity: O(N), where N is the size of the given array. We are using the Linear Search algorithm, which iterates linearly resulting in N time complexity.

Space Complexity: O(1), as we are not using any extra space to solve this problem.
'''

class Optimized:
    def searchInsert(self, nums, target):
        n = len(nums)
        low, high = 0, n - 1
        ans = n

        # Applying Binary Search Algorithm
        while low <= high:
            mid = (low + high) // 2

            # If mid element is greater than 
            # or equal to target, update ans 
            # and search the left half
            if nums[mid] >= target:
                ans = mid
                high = mid - 1
            else:
                # Otherwise, search the right half
                low = mid + 1

        return ans

if __name__ == "__main__":
    nums = [1, 3, 5, 6]
    target = 5

    # Create an instance of the Optimized class
    sol = Optimized()

    # Find the insertion index
    ind = sol.searchInsert(nums, target)

    print("Optimized - The index is:", ind)


'''

Complexity Analysis: 
Time Complexity: O(logN), where N is the size of the given array. We are using the Binary Search algorithm, which divides the search space in half each time, resulting in a logarithmic time complexity.

Space Complexity: O(1), as we are not using any extra space to solve this problem.'''