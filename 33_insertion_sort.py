
'''
Title: Insertion Sort
Description: Sort an array in ascending order by inserting each element into its correct
position among the previously sorted elements.

test Cases:
    # nums = [13, 46, 24, 52, 20, 9] -> [9, 13, 20, 24, 46, 52]
    # nums = [5, 1, 4, 2] -> [1, 2, 4, 5]
    # nums = [1, 2, 3] -> [1, 2, 3]

Approaches:
1. Insertion Sort:
    - Take one element from the unsorted portion.
    - Shift larger sorted elements one position to the right.
    - Insert the element into the first valid position.
    - Repeat for every remaining element.
'''

class Insertion:
    # Function to sort the array using insertion sort
    def insertionSort(self, nums):
        n = len(nums) # Size of the array 
        
        # For every element in the array 
        for i in range(1, n):
            key = nums[i] # Current element as key 
            j = i - 1
            
            # Shift elements that are greater than key by one position
            while j >= 0 and nums[j] > key:
                nums[j + 1] = nums[j]
                j -= 1
            
            nums[j + 1] = key # Insert key at correct position
        
        return nums

if __name__ == "__main__":
    # Create an instance of solution class
    solution = Insertion()
    
    nums = [13, 46, 24, 52, 20, 9]
    
    print("Before Using Insertion Sort:")
    for num in nums:
        print(num, end=" ")
    print()
    
    # Function call for insertion sort
    nums = solution.insertionSort(nums)
    
    print("After Using Insertion Sort:")
    for num in nums:
        print(num, end=" ")
    print()

'''
Complexity Analysis  
Time Complexity: O(N2) for the worst and average cases, where N is the size of the array. This is because the outer loop runs N times, and for each pass, the inner loop runs up to N times as well, resulting in approximately N xN operations, hence O(N2). The best-case time complexity occurs when the array is already sorted, in which case the inner loop doesn't run at all, leading to a time complexity of O(N).

Space Complexity: O(1) because Insertion Sort is an in-place sorting algorithm, meaning it sorts the array by modifying the original array without using additional data structures that grow with the size of the input.
'''