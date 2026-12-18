

'''
Title: Upper Bound
Description: Given a sorted array and x, return the index of the first element strictly greater than x. If no such element exists, return the array length.

test Cases:
    # nums = [1, 2, 2, 3], x = 2 -> 3
    # nums = [1, 2, 2, 3], x = 0 -> 0
    # nums = [1, 2, 2, 3], x = 3 -> 4
    # Edge case: nums = [], x = 2 -> 0

Approaches:
1. Linear Search:
    - Return the first index whose value is greater than x.
2. Binary Search:
    - When a middle value is greater than x, save its index and continue searching left.
    - Otherwise, continue searching right.
'''

class BruteForce:
    # Function to find the upper bound
    def upperBound(self, nums, x):
        n = len(nums)
        # Iterate over each element
        for i in range(n):
            # Return the index if the 
            # element is greater than x
            if nums[i] > x:
                return i
        # If no element is greater 
        # than x, return n
        return n

if __name__ == "__main__":
    nums = [3, 5, 8, 9, 15, 19]
    x = 9

    # Create an instance of the BruteForce class
    sol = BruteForce()

    # Find the upper bound index for x
    ind = sol.upperBound(nums, x)

    print("BruteForce - The upper bound is the index:", ind)

'''Complexity Analysis: 
Time Complexity: O(N), where N is the size of the given array. In the worst case, we have to traverse the entire array, which is the time complexity of the linear search algorithm.

Space Complexity: O(1), as we are using no extra space to solve this problem.'''


class Optimized:
    # Function to find the upper bound
    def upperBound(self, nums, x):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        # Binary search to find the upper bound
        while low <= high:
            # Calculate mid index
            mid = (low + high) // 2

            # Update ans if current
            #  element is greater than x
            if nums[mid] > x:
                ans = mid
                high = mid - 1
            else:
                # Otherwise, move to the right half
                low = mid + 1

        return ans

if __name__ == "__main__":
    nums = [1, 2, 2, 3]
    x = 2

    # Create an instance of the Optimized class
    sol = Optimized()

    # Function call to find the upper bound
    ind = sol.upperBound(nums, x)

    print("Optimized - The upper bound is the index:", ind)

'''Complexity Analysis: 
Time Complexity: O(logN), where N is the size of the given array. We are using the Binary Search algorithm, which divides the search space in half each time, resulting in a logarithmic time complexity.

Space Complexity: O(1), as we are not using any extra space to solve this problem.'''