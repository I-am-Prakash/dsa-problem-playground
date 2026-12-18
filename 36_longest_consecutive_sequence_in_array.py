'''
Title: Longest Consecutive Sequence in an Array
Description: Find the length of the longest sequence of consecutive integers in an array.

test Cases:
    # nums = [100, 4, 200, 1, 3, 2] -> 4
    # nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1] -> 9
    # nums = [1, 2, 2, 3] -> 3
    # Edge case: nums = [] -> 0

Approaches:
1. Brute Force Approach:
    - For each element, search linearly for the next consecutive value.
    - Increase the sequence length while the next value exists.
    - Track the longest sequence found.
2. Better Approach:
    - Sort the array.
    - Traverse the sorted elements and merge consecutive values.
    - Ignore duplicates and reset the count when a gap is found.
3. Optimized Approach:
    - Insert every element into a set.
    - Start counting only from elements that do not have a predecessor.
    - Traverse consecutive successors and update the longest length.
'''

class BruteForce:
    # Helper function to perform linear search
    def linearSearch(self, nums, num):
        n = len(nums)
        # Traverse through the array
        for i in range(n):
            if nums[i] == num:
                return True
        return False

    def longestConsecutive(self, nums):
        # If the array is empty
        if len(nums) == 0:
            return 0
        n = len(nums)
        # Initialize the longest sequence length
        longest = 1

        # Iterate through each element in the array
        for i in range(n):
            # Current element
            x = nums[i]
            # Count of the current sequence
            cnt = 1

            # Search for consecutive numbers
            while self.linearSearch(nums, x + 1):
                # Move to the next number in the sequence
                x += 1
                # Increment the count of the sequence
                cnt += 1

            # Update the longest sequence length found so far
            longest = max(longest, cnt)
        return longest

if __name__ == "__main__":
    a = [100, 4, 200, 1, 3, 2]

    # Create an instance of the Solution class
    solution = BruteForce()

    # Function call for longest consecutive sequence
    ans = solution.longestConsecutive(a)
    print(f"Brute Force - The longest consecutive sequence of {a} is", ans)

'''
Complexity Analysis:
Time Complexity: O(N3), where N is the size of the array.
In the worst case, all N elements form a single consecutive sequence. Each element in nums is checked in the outer loop O(N) times. The inner while loop could also run O(N) times for one outer iteration. Since linearSearch() is called inside the conditional statement of the while loop and itself runs in O(N), this results in a cubic time complexity.

Space Complexity: O(1), as we are not using any extra space to solve this problem.
'''

class BetterApproach:
    def longestConsecutive(self, nums):
        n = len(nums)

        # Return 0 if array is empty
        if n == 0:
            return 0 

        nums.sort()

        # Track last smaller element
        lastSmaller = float('-inf') 
        # Count current sequence length
        cnt = 0 
        # Track longest sequence length
        longest = 1 

        for i in range(n):
            # If consecutive number exists
            if nums[i] - 1 == lastSmaller:
                # Increment sequence count
                cnt += 1 
                # Update last smaller element
                lastSmaller = nums[i] 
            # If consecutive number doesn't exist
            elif nums[i] != lastSmaller:
                # Reset count for new sequence
                cnt = 1 
                # Update last smaller element
                lastSmaller = nums[i] 
            # Update longest if needed
            longest = max(longest, cnt) 
        return longest

# Sample array
a = [100, 4, 200, 1, 3, 2]

# Create an instance of solution class
solution = BetterApproach() 
# Function call for finding longest consecutive sequence
ans = solution.longestConsecutive(a) 
print("BetterApproach - The longest consecutive sequence is", ans)

'''
Complexity Analysis 
Time Complexity: O(NlogN) + O(N), here N is the size of the given array. Here, O(NlogN) is for sorting the array. To find the longest sequence, we use a loop that results in O(N).

Space Complexity: O(1), as we are not using any extra space to solve this problem.
'''
class optimized:
    def longestConsecutive(self, nums):
        n = len(nums)
        # If the array is empty
        if n == 0:
            return 0 

        # Initialize the longest sequence length
        longest = 1 
        st = set()

        # Put all the array elements into the set
        for i in range(n):
            st.add(nums[i])

        # Traverse the set to find the longest sequence
        for it in st:
            # Check if 'it' is a starting number of a sequence
            if it - 1 not in st:
                # Initialize the count of the current sequence
                cnt = 1 
                # Starting element of the sequence
                x = it 

                # Find consecutive numbers in the set
                while x + 1 in st:
                    # Move to the next element in the sequence
                    x = x + 1 
                    # Increment the count of the sequence
                    cnt = cnt + 1 
                # Update the longest sequence length
                longest = max(longest, cnt)
        return longest

if __name__ == "__main__":
    a = [100, 4, 200, 1, 3, 2] 
    # Create an instance of the solution class
    solution = optimized() 
    # Function call to find the longest consecutive sequence
    ans = solution.longestConsecutive(a) 
    print("optimized -The longest consecutive sequence is", ans)

'''
Complexity Analysis 
Time Complexity: O(N) + O(2xN) ~ O(3xN), where N is the size of the array. The function takes O(N) to insert all elements into the set data structure. After that, for every starting element, we find the consecutive elements. Although nested loops are used, the set will be traversed at most twice in the worst case. Therefore, the time complexity is O(2xN) instead of O(N2).

Space Complexity: O(N), as we use a set data structure to solve this problem.
Note: The time complexity assumes that we use an unordered_set, which has O(1) time complexity for set operations.

In the worst case, if the set operations take O(N), the total time complexity would be approximately O(N2). If we use a set instead of an unordered_set, the set operations will have a time complexity of O(logN), resulting in a total time complexity of O(NlogN).
'''

