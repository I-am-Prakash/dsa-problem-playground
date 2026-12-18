'''
Title: Largest Element
Description: Given an array of integers, return the largest element.

test Cases:
    # [3, 2, 1, 5, 2] -> 5
    # [10, 20, 30, 40, 50] -> 50
    # [-1, -2, -3, -4, -5] -> -1
    # Edge case: [7] -> 7

Approaches:
1. Brute Force:
    - Sort the array and return its last element.
2. Optimized:
    - Traverse the array and keep track of the maximum element seen so far.
'''
class BruteForce:
    def largestElement(self, nums):
        # Sort the list 
        nums.sort()

        # Largest element will be 
        # at the last index of the list
        largest = nums[-1]

        # Return the largest element
        return largest

# Main function
if __name__ == "__main__":
    nums = [3, 2, 1, 5, 2]

# Create an instance of the Solution class
    sol = BruteForce()
    
    largest = sol.largestElement(nums)

    # Print the largest element
    print(largest)

'''
Complexity Analysis 
Time Complexity: O(N * logN), as we are sorting the array, where N is the length of the array.
Space Complexity: O(log(n)) if we use c++ sort() method.
'''

class Optimized:
    def largestElement(self, nums):
        # Initialize max_val as the first element
        max_val = nums[0]

        # Traverse the entire list
        for num in nums[1:]:
            """
            If the current element is greater 
            than max_val, update max_val
            """
            if num > max_val:
                max_val = num

        # Return the largest element found
        return max_val

# Main function
if __name__ == "__main__":
    nums = [3, 2, 1, 5, 2]

    # Create an instance of the Optimized class
    sol = Optimized()

    # Find and print the largest element in the list
    print("The largest element in the list is:", sol.largestElement(nums))

'''
Complexity Analysis 
Time Complexity: O(N) , since there is linear traversal of the array, where N is the length of the array.
Space Complexity: O(1), as only a couple of variables are used.
'''