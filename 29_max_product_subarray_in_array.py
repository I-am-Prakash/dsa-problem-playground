'''
Title: Maximum Product Subarray
Description: Find the maximum product obtainable from a contiguous subarray in the given array.

test Cases:
    # nums = [4, 5, 3, 7, 1, 2] -> 420
    # Edge case: nums = [-2, 0, -1] -> 1
    # nums = [-2, 3, -4] -> 24

Approaches:
1. Brute Force Approach:
    - Generate every possible subarray.
    - Calculate the product of every subarray.
    - Return the maximum product found.
2. Better Approach:
    - Fix each element as the starting element.
    - Extend the subarray from that start and update the running product.
    - Track the maximum product across all subarrays.
3. Optimized Approach:
    - Traverse the array from left to right and right to left.
    - Maintain prefix and suffix products.
    - Reset the products when a zero is encountered.
    - Return the maximum prefix or suffix product.
'''

class BruteForce:
    # Function to find the maximum product subarray
    def maxProduct(self, nums):
        # Initialize result to minimum possible integer
        result = float('-inf')

        # Iterate through all subarrays
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                prod = 1

                # Calculate product of subarray 
                for k in range(i, j + 1):
                    prod *= nums[k]

                # Update result with the maximum product found
                result = max(result, prod)

        # Return the maximum product found
        return result

if __name__ == "__main__":
    nums = [4, 5, 3, 7, 1, 2]
    
    # Create an instance of the Solution class
    sol = BruteForce()
    
    maxProd = sol.maxProduct(nums)

    # Print the result
    print(f"Brute Force - {nums} The maximum product subarray:", maxProd)

'''
Complexity Analysis 
Time Complexity: O(N3) for using 3 nested loops for finding all possible subarrays and their product. Here N is the size of the array.

Space Complexity: O(1), as no additional space is used apart from the input array.
'''


class BetterApproach:
    # Function to find maximum product subarray
    def maxProduct(self, nums):
        # Initialize result with first element of nums
        result = nums[0]

        """ Iterate through each element
        as a starting point of subarray """
        for i in range(len(nums)):
            # Initialize p with nums[i]
            p = nums[i]

            """ Iterate through subsequent elements
            to form subarrays starting from nums[i] """
            for j in range(i + 1, len(nums)):
                
                """ Update result with the
                max of current result and p """
                result = max(result, p)

                # Update p by multiplying with nums[j]
                p *= nums[j]

            # Update result for subarray ending at nums[i]
            result = max(result, p)

        # Return maximum product subarray found
        return result

if __name__ == "__main__":
        nums = [4, 5, 3, 7, 1, 2]

        # Create an instance of the Solution class
        sol = BetterApproach()

        maxProd = sol.maxProduct(nums)

        # Print the result
        print("Better Approach - The maximum product subarray:", maxProd)

'''
Complexity Analysis 
Time Complexity: O(N2) for using 2 nested loops for finding all possible subarrays and their product. Here N is the size of the array.

Space Complexity: O(1) as no additional space is used apart from the input array.
'''

class Optimized:
    # Function to find the product of elements in maximum product subarray
    def maxProduct(self, nums):
        n = len(nums)
        
        ans = float('-inf') # to store the answer
        
        # Indices to store the prefix and suffix multiplication
        prefix, suffix = 1, 1
        
        # Iterate on the elements of the given array
        for i in range(n):
            
            # Resetting the prefix and suffix multiplication if they turn out to be zero
            if prefix == 0: 
                prefix = 1
            if suffix == 0: 
                suffix = 1
            
            # update the prefix and suffix multiplication
            prefix *= nums[i]
            suffix *= nums[n - i - 1]
            
            # store the maximum as the answer
            ans = max(ans, max(prefix, suffix))
        
        # return the result
        return ans

# Example usage
nums = [4, 5, 3, 7, 1, 2]
sol = Optimized()
ans = sol.maxProduct(nums)
print("Optimized - The product of elements in maximum product subarray is:", ans)

'''
Complexity Analysis:
Time Complexity: O(N), where N is the size of the array
Traversing the given array using single for loop takes linear time.

Space Complexity: O(1), as only couple of variables are used.
'''