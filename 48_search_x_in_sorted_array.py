

'''
Title: Search X in a Sorted Array
Description: Given a sorted array and a target, return an index where the target occurs, or -1 if it is absent.

test Cases:
    # nums = [-1, 0, 3, 5, 9, 12], target = 9 -> 4
    # nums = [-1, 0, 3, 5, 9, 12], target = 2 -> -1
    # Edge case: nums = [], target = 1 -> -1

Approaches:
1. Iterative Binary Search:
    - Compare the target with the middle element and discard the half that cannot contain it.
2. Recursive Binary Search:
    - Apply the same middle-element comparison recursively to the remaining half.
'''

class IterativeSol:
    # Function to find the given target in a sorted array
    def search(self, nums, target):
        n = len(nums) # Size of array 
        
        # Pointers to define the search space
        low, high = 0, n - 1

        # Until the search space is not empty
        while low <= high:
            # Find the middle element
            mid = (low + high) // 2

            # If it matches the target
            if nums[mid] == target:
                return mid
                
            # If the target is greater than middle element 
            elif target > nums[mid]:
                low = mid + 1
                
            # Otherwise
            else:
                high = mid - 1

        # If the target is not found
        return -1

# Creating an instance of Solution class
sol = IterativeSol()

# Test the function
a = [-1, 0, 3, 5, 9, 12]
target = 9

# Function call to find the given target in a sorted array
ind = sol.search(a, target)

if ind == -1:
    print("BruteForce - The target is not present.")
else:
    print("BruteForce - The target is at index:", ind)

'''Complexity Analysis:
Time Complexity: O(log(N)) (where N is the size of the given array)
In each step, the search space is divided into two halves. In the worst case, this process will continue until the search space can no longer be divided and the number of divisions required to reduce the array size to one is log(N), making the overall time complexity O(log(N)).

Space Complexity: O(1)
Using only a couple of variables.'''

class RecursiveSol:
    # Helper function to find the target in the given range
    def func(self, nums, low, high, target):
        # base case
        if low > high:
            return -1

        # to store the index of target
        mid = (low + high)//2
        
        # If target is found, return the index 
        if nums[mid] == target:
            ind = mid
        
        # Else if nums[mid] > target, search is left space 
        elif nums[mid] > target:
            ind = self.func(nums, low, mid-1, target)
        
        # Else search in right space
        else:
            ind = self.func(nums, mid+1, high, target)

        return ind  # Return the index 

    # Function to find the given target in a sorted array
    def search(self, nums, target):
        n = len(nums)
        
        # Find the target in the whole array
        return self.func(nums, 0, n-1, target)

def main():
    a = [-1, 0, 3, 5, 9, 12] 
    target = 9 

    # Creating an instance of Solution class
    sol = RecursiveSol() 

    # Function call to find the given target in a sorted array
    ind = sol.search(a, target)
    
    if ind == -1:
        print("RecursiveSol - The target is not present.")
    else:
        print("RecursiveSol - The target is at index:", ind)

if __name__ == "__main__":
    main()

'''Complexity Analysis:
Time Complexity: O(logN), where N is the size of the array
In each step, the search space is divided into two halves. In the worst case, this process will continue until the search space can no longer be divided and the number of divisions required to reduce the array size to one is log(N), making the overall time complexity O(logN).

Space Complexity: O(logN), due to the recursion stack space.'''