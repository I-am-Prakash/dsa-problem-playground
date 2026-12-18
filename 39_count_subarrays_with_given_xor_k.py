

'''
Title: Count Subarrays with XOR K
Description: Given an integer array and a target k, count all contiguous subarrays whose bitwise XOR is k.

test Cases:
    # nums = [4, 2, 2, 6, 4], k = 6 -> 4
    # nums = [1, 2, 3], k = 0 -> 1
    # nums = [1, 2, 3], k = 7 -> 0
    # Edge case: nums = [], k = 0 -> 0

Approaches:
1. Brute Force:
    - Enumerate every subarray and recalculate its XOR.
2. Improved Brute Force:
    - Fix each starting index and extend the subarray while maintaining its XOR.
3. Prefix XOR with a Frequency Map:
    - Track the running prefix XOR and its occurrence count.
    - For each position, count earlier prefix XORs equal to the current XOR XOR k.
'''

class BruteForce:
    # Function to count the number of subarrays with XOR k
    def subarraysWithXorK(self, nums, k):
        n = len(nums)
        cnt = 0

        # Step 1: Generate subarrays
        for i in range(n):
            for j in range(i, n):
                xorr = 0
                # Step 2: Calculate XOR of all elements in the subarray
                for K in range(i, j + 1):
                    xorr ^= nums[K]
                # Step 3: Check XOR and count
                if xorr == k:
                    cnt += 1
        return cnt

if __name__ == "__main__":
    a = [4, 2, 2, 6, 4]
    k = 6

    # Create an instance of the Solution class
    solution = BruteForce()

    # Function call to get the result
    ans = solution.subarraysWithXorK(a, k)
 
    print("BruteForce -The number of subarrays with XOR k is:", ans)


'''Complexity Analysis 
Time Complexity: O(N3), where N is the size of the array. This is because we are using three nested loops, each running approximately N times.

Space Complexity: O(1) since we are not using any additional space.'''


class BetterApproach:
    # Function to count the number of subarrays with XOR k
    def subarraysWithXorK(self, nums, k):
        n = len(nums)
        cnt = 0

        # Step 1: Generate subarrays
        for i in range(n):
            xorr = 0
            for j in range(i, n):
                # Step 2: Calculate XOR of all elements in the subarray
                xorr ^= nums[j]

                # Step 3: Check XOR and count
                if xorr == k:
                    cnt += 1
        return cnt

if __name__ == "__main__":
    a = [4, 2, 2, 6, 4]
    k = 6

    # Create an instance of the Solution class
    solution = BetterApproach()

    # Function call to get the result
    ans = solution.subarraysWithXorK(a, k)
    
    print("BetterApproach - The number of subarrays with XOR k is:", ans)

'''Complexity Analysis  
Time Complexity: O(N2), where N is the size of the array. Since we are using two nested loops, each running for N times, the time complexity will be approximately O(N2).

Space Complexity: O(1) as we are not using any additional space.'''


class optimized:
    def subarraysWithXorK(self, nums, k):
        n = len(nums)
        xr = 0
        mpp = {}
        # setting the value of 0.
        mpp[xr] = mpp.get(xr, 0) + 1
        cnt = 0

        for i in range(n):
            # prefix XOR till index i:
            xr = xr ^ nums[i]

            # By formula: x = xr ^ k:
            x = xr ^ k

            # add the occurrence of xr ^ k to the count:
            cnt += mpp.get(x, 0)

            # Insert the prefix xor till index i into the map:
            mpp[xr] = mpp.get(xr, 0) + 1

        return cnt

if __name__ == "__main__":
    a = [4, 2, 2, 6, 4]
    k = 6

    # Create an instance of the Solution class
    solution = optimized()

    # Function call to get the result
    ans = solution.subarraysWithXorK(a, k)

    print("The number of subarrays with XOR k is:", ans)

'''Complexity Analysis 
Time Complexity: O(N) or O(NxlogN), where N is the size of the array. If we use an unordered_map in C++, the time complexity is O(N). However, with a map data structure, the time complexity is O(NxlogN). In the worst case for an unordered_map, the searching time can increase to O(N), making the overall time complexity O(N2).

Space Complexity: O(N), as we are using a map data structure.'''