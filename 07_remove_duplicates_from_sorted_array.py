'''
This code provides two implementations to remove duplicates from a sorted array. 
The first implementation uses a brute-force approach with a set to store unique elements, 
while the second implementation uses an optimized two-pointer technique to achieve the same result in-place.

test Cases:
    # [1,1,2,2,2,3,3] -> [1,2,3]
    # [0,0,1,1,1,2,2,3,3,4] -> [0,1,2,3,4]
Approaches:
    1. Brute Force: Use a set to store unique elements and then copy them back to the array.
    2. Optimized: Use two pointers to remove duplicates in-place.
'''



def printArray(nums, n):
    for i in range(n):
        print(nums[i], end=" ")
    print()

class BruteForce:
    # Function to remove duplicates from the array
    def removeDuplicates(self, nums):
        
        # Set data structure to store unique elements
        s = set()
        
        # Add all elements from array to the set
        for val in nums:
            s.add(val)
        
        # Get the sorted list of unique elements
        sorted_unique = sorted(s)
        
        # Copy unique elements from sorted list to array
        for j in range(len(sorted_unique)):
            nums[j] = sorted_unique[j]
        
        # Return the number of unique elements
        return len(sorted_unique)

# Helper function to print first n elements of the array


if __name__ == "__main__":
    nums = [1, 1, 2, 2, 2, 3, 3]
    
    print("Original Array: ", end="")
    printArray(nums, len(nums))
    
    # Create an instance of the Solution class
    sol = BruteForce()
    
    # Function call to remove duplicates from array
    k = sol.removeDuplicates(nums)
    
    print("Brute Force - Array after removing the duplicates: ", end="")
    printArray(nums, k)

'''
Complexity Analysis 
Time Complexity: O(N * log N) + O(N), where inserting N elements into the ordered set takes O(N log N), and copying the unique elements back into the array takes O(N).

Space Complexity: O(N) because in the worst case, all the elements of the array can be unique and it will take O(N) space. Here N represents the size of the array.
'''

class Optimized:
    # Function to remove duplicates from the list
    def removeDuplicates(self, nums):
      
        
        # Initialize pointer for unique elements
        i = 0
        
        # Iterate through the list
        for j in range(1, len(nums)):
            """ If current element is different 
            from the previous unique element"""
            if nums[i] != nums[j]:
                
                """ Move to the next position in 
                the list for the unique element"""
                i += 1
                
                """ Update the current position 
                with the unique element"""
                nums[i] = nums[j]
        
        # Return the number of unique elements
        return i + 1

# Main function to test the implementation
if __name__ == "__main__":
    nums = [1, 1, 2, 2, 2, 3, 3]
    
    # Create an instance of the Solution class
    solution = Optimized()
    
    # Call removeDuplicates to remove duplicates from nums
    k = solution.removeDuplicates(nums)
    
    print("The list after removing duplicate elements is ")
    for i in range(k):
        print(nums[i], end=" ")
    print()

'''
Complexity Analysis 
Time Complexity: O(N), for single traversal of the array, where N is the size of the array.

Space Complexity: O(1), not using any extra space.
'''