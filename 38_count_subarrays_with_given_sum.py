

'''
Title: Count Subarrays with Given Sum
Description: Given an integer array and a target k, count all contiguous subarrays whose elements sum to k.

test Cases:
    # nums = [3, 1, 2, 4], k = 6 -> 2
    # nums = [1, 1, 1], k = 2 -> 2
    # nums = [1, 2, 3], k = 7 -> 0
    # Edge case: nums = [], k = 0 -> 0

Approaches:
1. Brute Force:
    - Enumerate every subarray and recalculate its sum.
2. Improved Brute Force:
    - Fix each starting index and extend the subarray while maintaining its sum.
3. Prefix Sum with a Frequency Map:
    - Track the running prefix sum and its occurrence count.
    - For each position, count earlier prefix sums equal to the current sum minus k.
'''

class BruteForce:
    def subarraySum(self, nums, k):
        n = len(nums)
        # Number of subarrays
        cnt = 0

        # starting index i
        for i in range(n):
            # ending index j
            for j in range(i, n):

                # calculate the sum of subarray [i...j]
                sum = 0
                for K in range(i, j + 1):
                    sum += nums[K]

                # Increase the count if sum == k:
                if sum == k:
                    cnt += 1
        return cnt

if __name__ == "__main__":
    solution = BruteForce()
    nums = [3, 1, 2, 4]
    k = 6
    # Function call to find the result
    cnt = solution.subarraySum(nums, k)
    print("BruteForce -The number of subarrays is:", cnt)

'''Complexity Analysis 
Time Complexity: O(N3), where N is the size of the array. We are using three nested loops here. Though all loops are not running exactly N times, the time complexity will be approximately O(N3).

Space Complexity: O(1), as we are not using any extra space.'''


class BetterApproach:
    def subarraySum(self, nums, k):
        n = len(nums)
        # Number of subarrays
        count = 0

        # starting index
        for startIndex in range(n):
            currentSum = 0
            # ending index
            for endIndex in range(startIndex, n):
                # calculate the sum of subarray [startIndex...endIndex]
                # sum of [startIndex..endIndex-1] + nums[endIndex]
                currentSum += nums[endIndex]

                # Increase the count if currentSum == k:
                if currentSum == k:
                    count += 1
        return count

if __name__ == "__main__":
    solution = BetterApproach()
    nums = [3, 1, 2, 4]
    k = 6
    # Function call to find the result
    count = solution.subarraySum(nums, k)
    print("BetterApproach - The number of subarrays is:", count)

'''Complexity Analysis 
Time Complexity: O(N2), where N is the size of the array. We are using two nested loops here, each running for approximately N times. Therefore, the time complexity will be approximately O(N2).

Space Complexity: O(1), as we are not using any extra space to solve this problem.'''

class Optimized:
    def subarraySum(self, nums, k):
        n = len(nums)
        prefix_sum_map = {0: 1}
        current_prefix_sum = 0
        subarray_count = 0

        for i in range(n):
            # Add current element to the prefix sum:
            current_prefix_sum += nums[i]

            """Calculate the value to remove
           (current_prefix_sum - k)"""
            sum_to_remove = current_prefix_sum - k

            """ Add the number of subarrays 
            with the sum to be removed"""
            subarray_count += prefix_sum_map.get(sum_to_remove, 0)

            """ Update the count of  current
            prefix sum in the map"""
            prefix_sum_map[current_prefix_sum] = prefix_sum_map.get(current_prefix_sum, 0) + 1

        return subarray_count

if __name__ == "__main__":
    # Create an instance of the Solution class
    solution = Optimized()
    nums = [3, 1, 2, 4]
    k = 6
    # Function call to get the result
    subarray_count = solution.subarraySum(nums, k)
    print("Optimized - The number of subarrays is:", subarray_count)


'''Complexity Analysis 
Time Complexity: O(N) or O(NxlogN) depending on the map data structure used, where N is the size of the array. For example, if we use an unordered_map in C++, the time complexity will be O(N), but if we use a map, the time complexity will be O(NxlogN). The minimum complexity is O(N) as we are using a single loop to traverse the array.

Space Complexity: O(N) as we are using a map data structure.'''