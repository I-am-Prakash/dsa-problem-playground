'''
Title: Kadane's Algorithm for Maximum Subarray Sum
Description: Implementation of Kadane's algorithm to find the maximum sum of a contiguous subarray.

test Cases:
    # arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6 (subarray: [4, -1, 2, 1])
    # Edge case: arr = [1] -> 1 (subarray: [1])
    # arr = [5, 4, -1, 7, 8] -> 23 (subarray: [5, 4, -1, 7, 8])

Approaches:
    1. Brute Force Approach:
        - Use three nested loops to generate all possible subarrays and calculate their sums.
        - Keep track of the maximum sum found.
    2. Better Approach:
        - Use two nested loops to generate subarrays and calculate their sums.
        - Keep track of the maximum sum found.
    3. Optimized_01 Approach (Kadane's Algorithm):
        - Use a single loop to traverse the array while maintaining the current sum and maximum sum.
        - If the current sum becomes negative, reset it to zero.
    4. Optimized_02 Approach (Kadane's Algorithm with Subarray Tracking):
        - Extend the optimized approach to also keep track of the indices of the subarray with the maximum sum.
'''


class BruteForce:
    # Function to find maximum sum of subarrays
    def maxSubArray(self, nums):
        
        """ Initialize maximum sum with
        the smallest possible integer"""
        maxi = float('-inf')

        # Iterate over each starting index of subarrays
        for i in range(len(nums)):
            
            """ Iterate over each ending index
            of subarrays starting from i"""
            for j in range(i, len(nums)):
                
                """ Variable to store the sum
                of the current subarray"""
                sum = 0

                # Calculate the sum of subarray nums[i...j]
                for k in range(i, j + 1):
                    sum += nums[k]

                """ Update maxi with the maximum of itscurrent
                value and the sum of the current subarray"""
                maxi = max(maxi, sum)

        # Return the maximum subarray sum found
        return maxi

# Test
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

#create an isinstance of Solution class
sol = BruteForce()

maxSum = sol.maxSubArray(arr)

#Print the max sum of subarrays
print("Brute Force - The maximum subarray sum is:", maxSum)

'''
Complexity Analysis 
Time Complexity: O(N3), where N is the size of the array. Using three nested loops, each running approximately N times.

Space Complexity: O(1) no extra space used.
'''



class BetterApproach:
    # Function to find maximum sum of subarrays
    def maxSubArray(self, nums):
        
        """ Initialize maximum sum with
         the smallest possible integer"""
        maxi = float('-inf')

        # Iterate over each starting index of subarrays
        for i in range(len(nums)):
            
            """ Variable to store the sum
             of the current subarray"""
            sum = 0
            
            """ Iterate over each ending index
             of subarrays starting from i"""
            for j in range(i, len(nums)):
                
                """ Add the current element nums[j] to
                 the sum i.e. sum of nums[i...j-1]"""
                sum += nums[j]

                """ Update maxi with the maximum of its current
                 value and the sum of the current subarray"""
                maxi = max(maxi, sum)

        # Return the maximum subarray sum found
        return maxi

# Main function to test the Solution class
if __name__ == "__main__":
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

    # Create an instance of BetterApproach class
    sol = BetterApproach()

    maxSum = sol.maxSubArray(arr)

    # Print the max subarray sum
    print(f"Better Approach - The maximum subarray sum is: {maxSum}")

'''
Complexity Analysis 
Time Complexity:O(N2), for using two nested loops, each running approximately N times, here N is the size of the array.

Space Complexity: O(1) for not using any extra space.
'''


class Optimized_01:
    # Function to find maximum sum of subarrays
    def maxSubArray(self, nums):
        
        # maximum sum
        maxi = float('-inf') 
        
        # current sum of subarray
        sum = 0 
        
        # Iterate through the array
        for i in range(len(nums)):
            
            # Add current element to the sum
            sum += nums[i] 
            
            # Update maxi if current sum is greater
            if sum > maxi:
                maxi = sum 
            
            # Reset sum to 0 if it becomes negative
            if sum < 0:
                sum = 0 
        
        # Return the maximum subarray sum found
        return maxi

if __name__ == "__main__":
    arr = [ -2, 1, -3, 4, -1, 2, 1, -5, 4 ]

    # Create an instance of Optimized_01 class
    sol = Optimized_01()

    maxSum = sol.maxSubArray(arr)

    # Print the max subarray sum
    print(f"Optimized_01 - The maximum subarray sum is: {maxSum}")

'''
Complexity Analysis 
Time Complexity: O(N) for single traversal, here N is the size of the array.

Space Complexity: O(1), for not using any extra space.
'''


class Optimized_02:
    # Function to find maximum sum of subarrays and print the subarray having maximum sum
    def maxSubArray(self, nums):
        
        # maximum sum
        maxi = float('-inf') 
        
        # current sum of subarray
        sum = 0 
        
        # starting index of current subarray
        start = 0 
        
        # indices of the maximum sum subarray
        ansStart = -1
        ansEnd = -1
        
        # Iterate through the array
        for i in range(len(nums)):
            
            # update starting index if sum is reset
            if sum == 0:
                start = i
            
            # add current element to the sum
            sum += nums[i] 
            
            """ Update maxi and subarray indices
            if current sum is greater """
            if sum > maxi:
                maxi = sum
                ansStart = start
                ansEnd = i
            
            # Reset sum to 0 if it becomes negative
            if sum < 0:
                sum = 0
        
        # Printing the subarray
        print("The subarray is: [", end="")
        for i in range(ansStart, ansEnd + 1):
            print(nums[i], end=" ")
        print("]")

        # Return the maximum subarray sum found
        return maxi

if __name__ == "__main__":
    arr = [ -2, 1, -3, 4, -1, 2, 1, -5, 4 ]

    # Create an instance of Optimized_02 class
    sol = Optimized_02()

    maxSum = sol.maxSubArray(arr)

    # Print the max subarray sum
    print(f"Optimized_02 - The maximum subarray sum is: {maxSum}")

'''
Complexity Analysis 
Time Complexity: O(N), for using a single loop running N times, where N is the size of the array.

Space Complexity: O(1), for not using any extra space.
'''