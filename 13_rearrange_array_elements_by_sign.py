'''
This code defines two classes, BruteForce and Optimized, 
which provide methods to rearrange an array of integers such that positive and negative numbers 
are placed at even and odd indices respectively.

test Cases:
    # [1, 2, -4, -5] -> [1, -4, 2, -5]
    # [3, -2, 1, -5, 4, -6] -> [3, -2, 1, -5, 4, -6]
    # [1, -1, 2, -2, 3, -3] -> [1, -1, 2, -2, 3, -3]
    # [5, -3, 2, -1, 4, -2] -> [5, -3, 2, -1, 4, -2]

Approaches:
    1. The BruteForce -> Use two separate lists to store positive and negative numbers,
    and then fills the original array by placing positive numbers at even indices and negative numbers at odd indices.
    2. The Optimized -> creates a new result list and uses two pointers to place positive numbers at even indices and negative numbers at odd indices in a single pass through the original array.
'''

class BruteForce:
    # Function to rearrange the given array by signs
    def rearrangeArray(self, nums):
        n = len(nums)
        
        """ Define 2 vectors, one for storing positive 
        and other for negative elements of the array."""
        pos = []
        neg = []
  
        # Segregate the array into positives and negatives.
        for num in nums:
            if num > 0:
                pos.append(num)
            else:
                neg.append(num)
  
        # Positives on even indices, negatives on odd.
        for i in range(n // 2):
            nums[2 * i] = pos[i]
            nums[2 * i + 1] = neg[i]
        
        # Return the result
        return nums

if __name__ == "__main__":
    A = [1, 2, -4, -5]
    
    # Create an instance of Solution class
    sol = BruteForce()
    
    ans = sol.rearrangeArray(A)
    
    # Print the result
    print(f"Brute Force - Rearranged array {A} = ", " ".join(map(str, ans)))


'''
Complexity Analysis:
Time Complexity: O(N+N/2), where N is the size of the array. O(N) for traversing the array once for segregating positives and negatives and another O(N/2) for adding those elements alternatively to the array.

Space Complexity: O(N/2 + N/2) = O(N), N/2 space required to store each of the positive and negative elements in separate arrays.
'''



class Optimized:
    #Function to rearrange elements by their sign
    def rearrangeArray(self, nums):
        n = len(nums)
        
        # Initialize a result vector of size n
        ans = [0] * n  
        
        # Initialize indices for positive and negative elements
        posIndex, negIndex = 0, 1  
        
        # Traverse through each element in nums
        for i in range(n):
            if nums[i] < 0:
                
                """ If current element is negative, 
                place it at the next odd index in ans"""
                ans[negIndex] = nums[i]
                # Move to the next odd index
                negIndex += 2
                
            else:
                ans[posIndex] = nums[i]

                # Move to the next even index
                posIndex += 2
        
        # Return the rearranged array
        return ans

if __name__ == "__main__":
    A = [1, 2, -4, -5]
    
    # Create an instance of the Solution class
    sol = Optimized()
    ans = sol.rearrangeArray(A)
    
    # Print the rearranged array
    print(f"Optimized - Rearranged array {A} = ", " ".join(map(str, ans)))


'''
Complexity Analysis 
Time Complexity: O(N), for traversing the array only once where N is the length of the array.

Space Complexity: O(N) to store the resultant array.
'''