'''
Title: Second Largest Element
Description: Given an array of integers, return the second largest distinct element, or -1 when it does not exist.

test Cases:
    # [1,3,5,2] -> 3
    # [1,7,5,4,6] -> 6
    # Edge case: [1,1,1,1] -> -1
    # Edge case: [] -> -1
    # Edge case: [1] -> -1
    # [1,2,3,4,5] -> 4

Approaches:
1. Brute Force:
    - Sort the array and find the second largest distinct element.
2. Better Approach:
    - Use two traversals to find the largest and second largest elements.
3. Optimized:
    - Use a single traversal to track the largest and second largest elements.
'''

class BruteForce:
    
    # Function to find the second largest element
    def secondLargestElement(self, nums):
        n = len(nums)
        
        # Check if the array has less than 2 elements
        if n < 2:
            # Indicating no second largest element is possible
            return -1
        
        # Sort the list in ascending order
        nums.sort()

        # Largest element will be at last index
        largest = nums[-1]

        secondLargest = -1

        # Traverse the sorted list from right to left
        for i in range(n-2, -1, -1):

            ''' If the current element is not
            equal to the largest element'''
            if nums[i] != largest:

                ''' Assign the current element 
                as the second largest and break'''
                secondLargest = nums[i]
                break

        # Return the second largest element
        return secondLargest


# Main function
if __name__ == "__main__":
    nums = [1, 2, 4, 6, 7, 5]

   #Creating an instance of the Solution class
    sol = BruteForce()

    result = sol.secondLargestElement(nums)
    print(f"Second largest of {nums} BruteForce is: {result}")

'''
Complexity Analysis
- Time Complexity: O(n log n) due to sorting
- Space Complexity: O(1) as we are using only a constant amount of extra space
'''


class BetterApproach:

    def secondLargestElement(self, nums):
        # Get the length of the array
        n = len(nums)

        # Check if the array has less than 2 elements
        if n < 2:
            # If true, return -1 indicating there is no second largest element
            return -1 

        # Initialize variables to store the largest and second largest elements
        largest = float('-inf')
        secondLargest = float('-inf')

        # First traversal to find the largest element
        for i in range(n):
            largest = max(largest, nums[i])

        # Second traversal to find second largest element
        for i in range(n):
            if nums[i] > secondLargest and nums[i] != largest:
                secondLargest = nums[i]

        # Return the second largest element
        return -1 if secondLargest == float('-inf') else secondLargest


# Main function
if __name__ == "__main__":
    nums = [1, 2, 4, 6, 7, 5]

   #Creating an instance of the Solution class
    sol = BetterApproach()

    result = sol.secondLargestElement(nums)
    print(f"Second largest of {nums} BetterApproach is: {result}")

'''
Complexity Analysis
- Time Complexity:  O(N) + O(N) = O(2N), due to two linear traversals -> O(n) as we are traversing the array twice
- Space Complexity: O(1) as we are using only a constant amount of extra space
'''


class Optimized:
    def secondLargestElement(self, nums):

        if len(nums) < 2:
            return -1

        largest =  float('-inf')
        second_largest =  float('-inf')

        for num in nums:

            if num > largest:
                second_largest = largest
                largest = num

            elif num > second_largest and num != largest:
                second_largest = num

        return -1 if second_largest == float('-inf') else second_largest

# Main function
if __name__ == "__main__":
    nums = [1, 2, 4, 6, 7, 5]

   #Creating an instance of the Solution class
    sol = Optimized()

    result = sol.secondLargestElement(nums)
    print(f"Second largest of {nums} Optimized is: {result}")


'''
Complexity Analysis
- Time Complexity: O(N), as we are traversing the array only once, where N is the length of the array.
- Space Complexity: O(1), as we are using only a constant amount of extra space'''