

'''
Title: Floor and Ceil in a Sorted Array
Description: Given a sorted array and x, return the floor (greatest value less than or equal to x) and ceil (smallest value greater than or equal to x). Return -1 for either value when it does not exist.

test Cases:
    # nums = [3, 4, 4, 7, 8, 10], x = 5 -> [4, 7]
    # nums = [3, 4, 4, 7, 8, 10], x = 4 -> [4, 4]
    # nums = [3, 4, 4, 7, 8, 10], x = 11 -> [10, -1]
    # Edge case: nums = [], x = 5 -> [-1, -1]

Approaches:
1. Binary Search for the Floor:
    - Track the greatest value at most x and search for a larger qualifying value.
2. Binary Search for the Ceil:
    - Track the smallest value at least x and search for a smaller qualifying value.
'''

class Solution:
    def findFloor(self, nums, n, x):
        low, high = 0, n - 1
        ans = -1

        # Perform binary search to find the floor value
        while low <= high:
            mid = (low + high) // 2

            """Check if mid element lesser than 
			      or equal to x, if it is update ans 
		        and eliminate the left half """
            if nums[mid] <= x:
                ans = nums[mid]
                low = mid + 1
            else:
                high = mid - 1
        return ans

    def findCeil(self, nums, n, x):
        low, high = 0, n - 1
        ans = -1

        # Perform binary search to find the ceil value
        while low <= high:
            mid = (low + high) // 2

            """Check if mid element greater than 
			      or equal to x, if it is update ans 
		        and eliminate the right half """
            if nums[mid] >= x:
                ans = nums[mid]
                high = mid - 1
            else:
                low = mid + 1
        return ans

    # Function to find both floor and ceil of x 
    def getFloorAndCeil(self, nums, x):
        n = len(nums)

        """ Function call to find the floor 
		    value using helper functions"""
        floor = self.findFloor(nums, n, x)

        """ Function call to find the ceil 
		    value using helper functions"""
        ceil = self.findCeil(nums, n, x)

        return [floor, ceil]

if __name__ == "__main__":
    nums = [3, 4, 4, 7, 8, 10]
    x = 5

    # Create an instance of the Solution class
    sol = Solution()

    # Function call to get floor and ceil
    result = sol.getFloorAndCeil(nums, x)

    print("The floor and ceil are:", result[0], result[1])

'''
Complexity Analysis: 
Time Complexity: O(logN), where N is the size of the given array. We are using the Binary Search algorithm, which divides the search space in half each time, resulting in a logarithmic time complexity.

Space Complexity: O(1), as we are not using any extra space to solve this problem.
'''