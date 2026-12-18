'''
Title: Find the Smallest Divisor
Description: Given an array of positive integers and a limit, return the smallest positive divisor d such that the sum of ceil(nums[i] / d) for every element is at most the limit.

test Cases:
    # nums = [1, 2, 3, 4, 5], limit = 8 -> 3
    # nums = [1, 2, 3, 4, 5], limit = 15 -> 1
    # nums = [1, 2, 3, 4, 5], limit = 5 -> 5
    # Edge case: nums = [7], limit = 1 -> 7
    # Edge case: nums = [1, 2], limit = 1 -> -1

Approaches:
1. Linear Search:
    - Try every divisor from 1 to the maximum array value.
    - Return the first divisor whose ceiling-division sum is within the limit.
2. Binary Search:
    - Search the divisor range from 1 to the maximum array value.
    - When the sum is within the limit, try a smaller divisor; otherwise, try a larger one.
'''

import math

class Bruteforce:
    # Function to find the smallest divisor
    def smallestDivisor(self, nums, limit):
        # Size of array
        n = len(nums)

        # Find the maximum element in nums
        maxi = max(nums)

        # Find the smallest divisor
        for d in range(1, maxi + 1):
            sum = 0

            """ Calculate the sum of ceil
            (nums[i] / d) for all elements """
            for num in nums:
                sum += math.ceil(num / d)

            # Check if the sum is <= limit
            if sum <= limit:
                return d

        # Return -1 if no valid divisor found
        return -1

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    limit = 8

    # Create an object of the Bruteforce class
    sol = Bruteforce()

    ans = sol.smallestDivisor(nums, limit)

    # Print the result
    print(f"Bruteforce - The minimum divisor is: {ans}")




class Optimized:
    """ Helper function to find the 
    summation of division values"""
    def sumByD(self, nums, limit):
        # Size of array
        n = len(nums)  
        
        # Find the summation of division values
        sum_val = 0
        for num in nums:
            sum_val += math.ceil(num / limit)
        return sum_val

    # Function to find the smallest divisor
    def smallestDivisor(self, nums, limit):
        n = len(nums)
        if n > limit:
            return -1
        
        # Initialize binary search bounds
        low = 1
        high = max(nums)

        # Apply binary search
        while low <= high:
            mid = (low + high) // 2
            if self.sumByD(nums, mid) <= limit:
                high = mid - 1
            else:
                low = mid + 1
        #Return the answer
        return low

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    limit = 8

    # Create an object of the Optimized class
    sol = Optimized()

    ans = sol.smallestDivisor(nums, limit)

    # Print the result
    print(f"Optimized - The minimum divisor is: {ans}")