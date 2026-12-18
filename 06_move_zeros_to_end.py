'''
Title: Move Zeroes to End
Description: Given an array, move all zeroes to the end while preserving the relative order of non-zero elements.

test Cases:
    # [1,0,2,3,2,0,0,4,5,1] -> [1,2,3,2,4,5,1,0,0,0]
    # [0,0,0,1,2,3] -> [1,2,3,0,0,0]
    # [1,2,3,0,0] -> [1,2,3,0,0]
    # Edge case: [0,0,0,0] -> [0,0,0,0]

Approaches:
1. Brute Force:
    - Store non-zero elements in a temporary array, then copy them back followed by zeroes.
2. Optimized:
    - Use a two-pointer technique to move non-zero elements to the front in a single pass.
'''

class BruteForce:
    # Function to move zeroes to the end
    def moveZeroes(self, nums):
        n = len(nums)

        """Create a temporary array 
        to store non-zero elements"""
        temp = [0] * n
        count = 0

        # Copy non-zero elements to temp
        for i in range(n):
            if nums[i] != 0:
                temp[count] = nums[i]
                count += 1

        # Copy non-zero elements back to nums
        for i in range(count):
            nums[i] = temp[i]

        # Fill the rest with zeroes
        for i in range(count, n):
            nums[i] = 0

if __name__ == "__main__":
    nums = [1, 0, 2, 3, 2, 0, 0, 4, 5, 1]

    # Create an instance of Solution class
    sol = BruteForce()
    sol.moveZeroes(nums)

    print("Array after moving zeroes:", nums)


class Optimized:
    def moveZeroes(self, nums):
        # j points to the position where next non-zero should go
        j = 0

        # Loop through each element in the array
        for i in range(len(nums)):
            # If current element is non-zero
            if nums[i] != 0:
                # Swap with the element at index j
                nums[i], nums[j] = nums[j], nums[i]

                # Move j forward
                j += 1

# Driver code
if __name__ == "__main__":
    # Input array
    arr = [1, 0, 2, 3, 2, 0, 0, 4, 5, 1]

    # Create Optimized instance and move zeroes
    sol = Optimized()
    sol.moveZeroes(arr)

    # Print updated array
    print("Array after moving zeroes:", " ".join(map(str, arr)))