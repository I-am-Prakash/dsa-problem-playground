

'''
Title: Find Minimum in a Rotated Sorted Array
Description: Given a non-empty rotated sorted array of distinct values, return its minimum element.

test Cases:
    # arr = [4, 5, 6, 7, 0, 1, 2, 3] -> 0
    # arr = [3, 4, 5, 1, 2] -> 1
    # arr = [1, 2, 3, 4] -> 1
    # Edge case: arr = [1] -> 1
    # Edge case: arr = [2, 1] -> 1

Approaches:
1. Linear Scan:
    - Traverse the array and keep the smallest value seen.
2. Binary Search:
    - Use the sorted halves to discard the region that cannot contain the minimum.
    - Track the smallest candidate found while narrowing the search.
'''

class Solution:
    # Function to find minimum element in a list
    def findMin(self, arr):
        
        # Initialize mini to maximum float value
        mini = float('inf') 
        for num in arr:
            
            """ Update mini with the
            smaller of mini and num"""
            mini = min(mini, num) 
        # Return the minimum element found
        return mini 

if __name__ == "__main__":
    arr = [4, 5, 6, 7, 0, 1, 2, 3]
    
     # Create an object of the Solution class
    sol = Solution()
    
    ans = sol.findMin(arr) 
    
    # Print the result
    print("The minimum element is:", ans)

'''
Complexity Analysis: 
Time Complexity:O(N), where N is size of the array. As the array is being traversed only once using a single loop.

Space Complexity:O(1), As no additional space is used.
'''

class Solution:
    """ Function to find minimum element
        in a rotated sorted array """
    def findMin(self, arr):
        # Initialize low and high indices
        low, high = 0, len(arr) - 1
        
        # Initialize ans to maximum integer value
        ans = float('inf')
        while low <= high:
            mid = (low + high) // 2
            
            # Check if left part is sorted
            if arr[low] <= arr[mid]:
                """ Update ans with minimum 
                    of ans and arr[low] """
                ans = min(ans, arr[low])
                
                # Move to the right part
                low = mid + 1
            else:
                """ Update ans with minimum 
                    of ans and arr[mid] """
                ans = min(ans, arr[mid])
                
                # Move to the left part
                high = mid - 1
        
        # Return the minimum element found
        return ans

if __name__ == "__main__":
    arr = [4, 5, 6, 7, 0, 1, 2, 3]
    
    #Create an instance of the Solution class
    sol = Solution()
    
    ans = sol.findMin(arr)
    
    print("The minimum element is:", ans)

'''Complexity Analysis: 
Time Complexity:O(log(N)), where N is size of the array. Because binary search is being used.

Space Complexity:O(1) As no additional space is used.'''