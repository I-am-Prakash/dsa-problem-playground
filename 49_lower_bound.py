

'''
Title: Lower Bound
Description: Given a sorted array and x, return the index of the first element greater than or equal to x. If no such element exists, return the array length.

test Cases:
    # nums = [1, 2, 2, 3], x = 2 -> 1
    # nums = [1, 2, 2, 3], x = 0 -> 0
    # nums = [1, 2, 2, 3], x = 4 -> 4
    # Edge case: nums = [], x = 2 -> 0

Approaches:
1. Linear Search:
    - Return the first index whose value is at least x.
2. Binary Search:
    - When a middle value is at least x, save its index and continue searching left.
    - Otherwise, continue searching right.
'''

class BruteForce:
    # Function to find the lower bound
    def lowerBound(self, nums, x):
        n = len(nums)
        for i in range(n):
            # Check the condition for 
            # the current element
            if nums[i] >= x:
                # If lower bound is found
                return i
        # If lower bound of 
        # target is not found
        return n

if __name__ == "__main__":
    arr = [1, 2, 2, 3]
    x = 2

    # Create an instance of the BruteForce class
    sol = BruteForce()

    # Function call to find the lower bound
    ind = sol.lowerBound(arr,  x)

    print("BruteForce - The lower bound is the index:", ind)

'''Complexity Analysis: 
Time Complexity: O(N), where N is the size of the given array. In the worst case, we have to traverse the entire array. This is the time complexity of the linear search algorithm.

Space Complexity: O(1), no extra space is used to solve this problem.'''


class Optimized:
    # Function to find the lower bound
    def lowerBound(self, nums, x):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        while low <= high:
            mid = (low + high) // 2

            # Check if mid element 
            # is a potential answer
            if nums[mid] >= x:
                ans = mid
                # Search left half
                high = mid - 1
            else:
                # Search right half
                low = mid + 1

        return ans

if __name__ == "__main__":
    nums = [1, 2, 2, 3]
    x = 2

    # Create an instance of the Optimized class
    sol = Optimized()

    # Function call to find the lower bound
    ind = sol.lowerBound(nums, x)

    print("Optimized - The lower bound is the index:", ind)

'''Complexity Analysis: 
Time Complexity: O(log N), where N is the size of the given array. For using the Binary Search algorithm, the search space is divided in half each time, resulting in a logarithmic time complexity.

Space Complexity: O(1), not using any extra space to solve this problem.'''