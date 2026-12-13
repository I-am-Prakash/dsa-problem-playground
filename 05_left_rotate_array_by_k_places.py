'''
This code provides two approaches to rotate an array to the left by k positions: a brute force approach and an optimized approach.

test Cases:
    # [1, 2, 3, 4, 5, 6], k = 2 -> [3, 4, 5, 6, 1, 2]
    # [1, 2, 3, 4, 5], k = 3 -> [4, 5, 1, 2, 3]
    # [1, 2, 3, 4, 5], k = 5 -> [1, 2, 3, 4, 5]
    # [1, 2, 3, 4, 5], k = 0 -> [1, 2, 3, 4, 5]

Approaches:
1. Brute Force: Create a temporary array to store the first k elements, shift the remaining elements to the left, and then copy the k elements from the temporary array to the end of the original array.
2. Optimized: Use array reversal technique to rotate the array in-place.
'''

# Helper function to print the array
def printArray(nums):
    for val in nums:
        print(val, end=" ")
    print()

class BruteForce:
    # Function to rotate the array to the left by k positions
    def rotateArray(self, nums, k):
        n = len(nums)  # Size of array
        k = k % n  # To avoid unnecessary rotations

        temp = []

        # Store first k elements in a temporary array
        for i in range(k):
            temp.append(nums[i])

        # Shift n-k elements of given array to the front
        for i in range(k, n):
            nums[i - k] = nums[i]

        # Copy back the k elements at the end
        for i in range(k):
            nums[n - k + i] = temp[i]


if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6]
    k = 2

    print("Initial array: ")
    printArray(nums)

    # Create an instance of the BruteForce class
    sol = BruteForce()

    # Function call to rotate the array to the left by k places
    sol.rotateArray(nums, k)

    print(f"Brute Force - Array after rotating elements by {k} places: ")
    printArray(nums)


class Optimized:
    # Function to reverse the array between start and end
    def reverseArray(self, nums, start, end):
        while start < end:
            temp = nums[start]
            nums[start] = nums[end]
            nums[end] = temp
            start += 1
            end -= 1

    # Function to rotate the array to the left by k positions
    def rotateArray(self, nums, k):
        n = len(nums)  # Size of array
        k = k % n  # To avoid unnecessary rotations
        
        # Reverse the first k elements
        self.reverseArray(nums, 0, k - 1)

        # Reverse the last n-k elements
        self.reverseArray(nums, k, n - 1)

        # Reverse the entire array
        self.reverseArray(nums, 0, n - 1)



if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6]
    k = 2

    print("Initial array: ")
    printArray(nums)

    # Create an instance of the Optimized class
    sol = Optimized()

    # Function call to rotate the array to the left by k places
    sol.rotateArray(nums, k)

    print(f"Optimized - Array after rotating elements by {k} places: ")
    printArray(nums)