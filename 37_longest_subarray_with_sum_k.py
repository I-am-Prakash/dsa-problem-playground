


'''
Title: Longest Subarray with Sum K
Description: Given an integer array and a target k, find the maximum length of a contiguous subarray whose elements sum to k. The array may contain positive and negative values.

test Cases:
    # nums = [-1, 1, 1], k = 1 -> 3
    # nums = [10, 5, 2, 7, 1, 9], k = 15 -> 4
    # nums = [1, 2, 3], k = 7 -> 0
    # Edge case: nums = [], k = 0 -> 0

Approaches:
1. Brute Force:
    - Enumerate every subarray and calculate its sum.
2. Prefix Sum with a Hash Map:
    - Track prefix sums and their earliest indices.
    - Look for a previous prefix sum equal to the current sum minus k.
    - Supports arrays with positive, zero, and negative values.
3. Sliding Window:
    - Expand and shrink a window while tracking its sum.
    - Works when all array values are non-negative.
'''

class BruteForce:
    def longestSubarray(self, nums, k):
        n = len(nums) 
        maxLength = 0

        # starting index
        for startIndex in range(n):
            # ending index
            for endIndex in range(startIndex, n):
                # add all the elements of 
                # subarray = nums[startIndex...endIndex]
                currentSum = 0
                for i in range(startIndex, endIndex + 1):
                    currentSum += nums[i]

                if currentSum == k:
                    maxLength = max(maxLength, endIndex - startIndex + 1)

        return maxLength

if __name__ == "__main__":
    nums = [-1, 1, 1]
    k = 1

    # Create an instance of the Solution class
    solution = BruteForce()
    # Function call to get the result
    length = solution.longestSubarray(nums, k)
    
    print("BruteForce - The length of the longest subarray is:", length)

'''
Complexity Analysis 
Time Complexity: O(N3), where N is the size of the array. Since we are using three nested loops, each running approximately N times.

Space Complexity: O(1), as we are not using any extra space.
'''


class OptimalPosAndNeg:
    def longestSubarray(self, nums, k):
        n = len(nums)  

        preSumMap = {}
        sum = 0
        maxLen = 0
        for i in range(n):
            # calculate the prefix sum till index i
            sum += nums[i]

            # if the sum equals k, update maxLen
            if sum == k:
                maxLen = max(maxLen, i + 1)

            # calculate the sum of remaining part i.e., sum - k
            rem = sum - k

            # calculate the length and update maxLen
            if rem in preSumMap:
                length = i - preSumMap[rem]
                maxLen = max(maxLen, length)

            # update the map if sum is not already present
            if sum not in preSumMap:
                preSumMap[sum] = i

        return maxLen

'''
Complexity Analysis 
Time Complexity: O(N) or O(NxlogN) depending on the map data structure used, where N is the size of the array. For example, using an unordered_map in C++ gives a time complexity of O(N) (though in the worst case, unordered_map takes O(N) to find an element, making the time complexity O(N2)). If we use a map data structure, the time complexity is O(NxlogN). The best case complexity is O(N) as we are traversing the array with a loop.

Space Complexity: O(N), since we are using a map data structure.
'''

if __name__ == "__main__":
    nums = [-1, 1, 1]
    k = 1

    # Create an instance of the Solution class
    solution = OptimalPosAndNeg()
    # Function call to get the result
    length = solution.longestSubarray(nums, k)
    
    print("Optimal Positive And Negative The length of the longest subarray is:", length)


class OptimalPosOnly:
    # Function to find the length of longest subarray having sum k
    def longestSubarray(self, nums, k):
        n = len(nums)
        
        # To store the maximum length of the subarray
        maxLen = 0
        
        # Pointers to mark the start and end of window
        left = 0
        right = 0
        
        # To store the sum of elements in the window
        sum = nums[0]
        
        # Traverse all the elements
        while right < n:
            
            # If the sum exceeds K, shrink the window
            while left <= right and sum > k:
                sum -= nums[left]
                left += 1
            
            # Store the maximum length
            if sum == k:
                maxLen = max(maxLen, right - left + 1)
            
            right += 1
            if right < n:
                sum += nums[right]
        
        return maxLen


nums = [10, 5, 2, 7, 1, 9]
k = 15

# Creating an object of Solution class
sol = OptimalPosOnly()

# Function call to find the length
# of longest subarray having sum k
ans = sol.longestSubarray(nums, k)

print(f"Optimal Positive Only The length of longest subarray having sum k is: {ans}")


'''Complexity Analysis:
Time Complexity: O(N), where N is the size of the array.
There are two pointers left and right which traverse the array at once taking linear time.

Space Complexity: O(1), as only a couple of variables are used.'''