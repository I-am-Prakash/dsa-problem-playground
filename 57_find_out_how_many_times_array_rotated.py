

'''
Title: Find How Many Times an Array Is Rotated
Description: Given a rotated sorted array of distinct values, return the number of left rotations. This equals the index of the minimum element.

test Cases:
    # nums = [4, 5, 6, 7, 0, 1, 2, 3] -> 4
    # nums = [1, 2, 3, 4, 5, 6, 7, 0] -> 7
    # nums = [1, 2, 3, 4] -> 0
    # Edge case: nums = [1] -> 0
    # Edge case: nums = [2, 1] -> 1

Approaches:
1. Linear Scan:
    - Find and return the index of the smallest value.
2. Binary Search:
    - Use the sorted halves to narrow the search to the minimum element.
    - Return the index of that minimum, which gives the rotation count.
'''

class BruteForce:
    """ Function to find the number of
        rotations in a rotated sorted array """
    def findKRotation(self, nums):
        # Get the size of the array
        n = len(nums)
        
        """ Initialize variables to store
            minimum value and its index """
        ans = float('inf')
        index = -1
        
        """ Iterate through the array to
            find the smallest element """
        for i in range(n):
            if nums[i] < ans:
                ans = nums[i] 
                index = i      
        # Return the index of smallest element
        return index

if __name__ == "__main__":
    # nums = [4, 5, 6, 7, 0, 1, 2, 3]  
    nums = [1,2,3,4, 5, 6, 7, 0]  
    
    
    #Create an instance of BruteForce class
    sol = BruteForce()
    
    ans = sol.findKRotation(nums)
    
    print(f"BruteForce - The array is rotated {ans} times.")

'''
Complexity Analysis: 
Time Complexity:O(N), where N is size of the array. As the array is being traversed only once using a single loop.

Space Complexity: As no additional space is used, so the Space Complexity is O(1).
'''

class Optimized:
    """ Function to find the number of
        rotations in a rotated sorted array """
    def findKRotation(self, nums):
        low, high = 0, len(nums) - 1
        ans = float('inf')
        index = -1
        while low <= high:
            mid = (low + high) // 2
            
            """ Search space is already sorted
                then nums[low] will always be
                the minimum in that search space """
            if nums[low] <= nums[high]:
                if nums[low] < ans:
                    index = low
                    ans = nums[low]
                break
            
            # If left part is sorted update the ans
            if nums[low] <= nums[mid]:
                if nums[low] < ans:
                    index = low
                    ans = nums[low]
                # Eliminate left half
                low = mid + 1
            else:
                """ update the ans if it 
                    is less than nums[mid] """
                if nums[mid] < ans:
                    index = mid
                    ans = nums[mid]
                # Eliminate right half
                high = mid - 1
        
        # Return the index as answer
        return index

if __name__ == "__main__":
    nums = [4, 5, 6, 7, 0, 1, 2, 3]
    
    # Create an object of the Solution class
    sol = Optimized()
    
    ans = sol.findKRotation(nums)
    
    # Print the result
    print(f"Optimized - The array is rotated {ans} times.")

'''Complexity Analysis: 
Time Complexity:O(logN), where N is size of the array. As binary search algorithm is being applied to solve the problem.

Space Complexity: As no additional space is used, so the Space Complexity is O(1).'''