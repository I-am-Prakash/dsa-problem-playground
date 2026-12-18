'''
Title: Next Permutation
Description: Implementation of two approaches to find the next lexicographical permutation of a given array.

test Cases:
    # nums = [1, 2, 3] -> [1, 3, 2]
    # nums = [3, 2, 1] -> [1, 2, 3]
    # nums = [1, 1, 5] -> [1, 5, 1]
    # Edge case: nums = [1] -> [1]

Approaches:
1. Brute Force Approach:
    - Generate all permutations of the given array.
    - Sort the permutations in lexicographical order.
    - Find the current permutation and return the next one.
2. Optimized Approach:
    - Find the first decreasing element from the right (pivot).
    - Find the element just greater than the pivot from the right.
    - Swap the pivot with this element.
    - Reverse the subarray to the right of the pivot to get the next permutation.
'''

class BruteForce:
    # Function to get the next permutation of given array
    def nextPermutation(self, nums):
        # Get all the Permutations
        ans = self.getAllPermutations(nums)

        index = -1  # Current permutation index

        ''' Perform a linear search to get the
        permutation of current permutation '''
        for i in range(len(ans)):
            if list(nums) == ans[i]:
                index = i
                break

        # Store the next permutation in-place
        next_perm = ans[0] if index == len(ans) - 1 else ans[index + 1]
        for i in range(len(nums)):
            nums[i] = next_perm[i]

        return

    ''' Function to generate all permutations of 
    the given array in sorted order '''
    def getAllPermutations(self, nums):
        ans = []  # To store the permutation

        # Recursive Helper function call 
        self.helperFunc(0, nums, ans)

        ans.sort()  # Sort the permutations
        return ans  # Return the result

    # Helper function to get all the permutations of the given array
    def helperFunc(self, ind, nums, ans):

        # Base case
        if ind == len(nums):
            # Add the permutation to the answer
            ans.append(nums[:])
            return

        # Traverse the array
        for i in range(ind, len(nums)):
            nums[ind], nums[i] = nums[i], nums[ind]  # Swap-In

            # Recursively call the helper function
            self.helperFunc(ind + 1, nums, ans)

            nums[ind], nums[i] = nums[i], nums[ind]  # Swap-Out

        return

if __name__ == "__main__":
    nums = [1, 2, 3]

    ''' Creating an instance of 
    Solution class '''
    sol = BruteForce()

    # Output
    print("Given array: ", end="")
    for x in nums:
        print(x, end=" ")

    # Function call to get the next permutation of given array
    sol.nextPermutation(nums)

    # Output
    print("\nBrute Force - Next Permutation: ", end="")
    for x in nums:
        print(x, end=" ")

'''
Complexity Analysis
Time Complexity: O(N × N! × log(N!)) The code generates all possible permutations of the array, which takes O(N × N!) time because there are N! permutations and each permutation has length N. After that, all permutations are sorted, which takes O(N × N! × log(N!)) time due to lexicographical comparison of vectors.
Space Complexity: O(N × N!) All permutations are stored in a 2D vector, requiring O(N × N!) space. The recursion stack uses O(N) additional space.
Note
Note that for C++ users, there is an STL function available to find the next permutation of the given array.

The function next_permutation() from the <algorithm> header modifies the array in-place to the next lexicographical permutation. If the array is already the highest permutation, it rearranges it to the lowest possible order (i.e., sorted in ascending order). This function runs in O(N) time and is the most efficient way to solve this problem in C++.
'''

class Optimized:
    # Function to get the next permutation of given array
    def nextPermutation(self, nums):
        n = len(nums)  # Size of the given array

        # To store the index of the first smaller element from right
        ind = -1

        # Find the first index from the end where nums[i] < nums[i+1]
        for i in range(n-2, -1, -1):
            if nums[i] < nums[i+1]:
                ind = i
                break

        ''' If no such index exists, array is in descending order
            So, reverse it to get the smallest permutation '''
        if ind == -1:
            nums.reverse()
            return

        # Find the element just greater than nums[ind] from the end
        for i in range(n-1, ind, -1):
            if nums[i] > nums[ind]:
                nums[i], nums[ind] = nums[ind], nums[i]  # Swap with nums[ind]
                break

        # Reverse the right half to get the next smallest permutation
        nums[ind+1:] = reversed(nums[ind+1:])
        return

if __name__ == "__main__":
    nums = [1, 2, 3]

    ''' Creating an instance of 
        Optimized class '''
    sol = Optimized()

    # Output the original array
    print("Given array: ", end="")
    for x in nums:
        print(x, end=" ")

    # Function call to get the next permutation of given array
    sol.nextPermutation(nums)

    # Output the next permutation
    print("\nOptimized - Next Permutation: ", end="")
    for x in nums:
        print(x, end=" ")

'''
Complexity Analysis
Time Complexity: O(N), where N is the size of the input array.
Finding the pivot takes O(N) time. Finding the next greater element also takes O(N) in the worst case. And, reversing the subarray takes O(N). All this adds up to a total of O(N) time complexity.

Space Complexity: O(1), as the modification is done in-place and no extra data structure was used apart from a few variables.
'''