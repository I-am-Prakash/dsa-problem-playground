'''
This code provides three different approaches to sort an array containing only 0s, 1s, and 2s.

test Cases:
    # nums = [2, 0, 1, 1, 0, 2] -> [0, 0, 1, 1, 2, 2]
    # nums = [0, 2, 1, 2, 0, 1] -> [0, 0, 1, 1, 2, 2]
    # nums = [0, 1, 2, 0, 1, 2] -> [0, 0, 1, 1, 2, 2]
    # nums = [2, 0,1] -> [0, 1, 2]

Approaches:
    1. Brute Force Approach:
        - Sort the array using the built-in sort function.
        - This approach has a time complexity of O(N log N).

    2. Better Approach:
        - Count the number of 0s, 1s, and 2s in the array.
        - Overwrite the original array based on the counts.
        - This approach has a time complexity of O(N) and space complexity of O(1).

    3. Optimized Approach (Dutch National Flag Algorithm):
        - Use three pointers (low, mid, high) to sort the array in a single pass.
        - This approach has a time complexity of O(N) and space complexity of O(1).
'''


class BruteForce:
    # Function to sort the array
    def sortZeroOneTwo(self, nums):
        # Sort the list using sorted() function
        nums.sort()

# Main function
if __name__ == "__main__":
    nums = [2, 0, 1, 1, 0, 2]
    
    # Create an instance of Solution class
    sol = BruteForce()
    
    sol.sortZeroOneTwo(nums)
    
    # Print the array elements
    print("Sort 3 values 0's,1's and 2's using Brute Force:", " ".join(map(str, nums)))

'''
Complexity Analysis 
Time Complexity: O(NxlogN), where N is the size of the array. As the optimal sorting take O(N * logN) time.

Space Complexity: O(1) no extra space is used to solve the problem.
'''

class BetterApproach:
    # Function to sort the array containing only 0s, 1s, and 2s
    def sortZeroOneTwo(self, nums):
        cnt0 = 0
        cnt1 = 0
        cnt2 = 0

        # Counting the number of 0s, 1s, and 2s in the array
        for num in nums:
            if num == 0:
                cnt0 += 1
            elif num == 1:
                cnt1 += 1
            else:
                cnt2 += 1

        """ Placing the elements in the
            original array based on counts """
        # placing 0's
        for i in range(cnt0):
            nums[i] = 0

        # placing 1's
        for i in range(cnt0, cnt0 + cnt1):
            nums[i] = 1

        # placing 2's
        for i in range(cnt0 + cnt1, len(nums)):
            nums[i] = 2

if __name__ == "__main__":
    nums = [0, 2, 1, 2, 0, 1]
    
    # Create an instance of Solution class
    sol = BetterApproach()
    
    sol.sortZeroOneTwo(nums)
    
    # Print the array elements after sorting
    print("Better approach sorting:")
    print(" ".join(map(str, nums)))

'''
Complexity Analysis 
Time Complexity: O(N)+O(N) = O(2N), where N is the size of the array. There are 2 traversals in the array to count the frequencies then in second iteration we are overwriting.

Space Complexity: O(1) no extra space used.
'''

class Optimized:
    # Function to sort the array containing only 0s, 1s, and 2s
    def sortZeroOneTwo(self, nums):
        # 3 pointers: low, mid, high
        low, mid, high = 0, 0, len(nums) - 1
        
        while mid <= high:
            if nums[mid] == 0:
                
                """ Swap nums[low] and nums[mid], then
                move both low and mid pointers forward"""
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
                
            elif nums[mid] == 1:
                
                # Move mid pointer forward
                mid += 1
                
            else:
                
                """ Swap nums[mid] and nums[high], 
                then move high pointer backward"""
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

# Main function for testing
if __name__ == "__main__":
    nums = [0, 2, 1, 2, 0, 1]
    
    # Create an instance of Optimized class
    sol = Optimized()

    sol.sortZeroOneTwo(nums)
    
    # Print the array elements after sorting
    print("Optimized approach sorting:")
    print(nums)


'''
Complexity Analysis 
Time Complexity: O(N), where N is the size of the array, as there is single traversal of the array.

Space Complexity: O(1), no extra space is used.
'''