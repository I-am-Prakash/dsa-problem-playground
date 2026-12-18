'''
Title: Reverse Pairs
Description: Count pairs (i, j) in an array such that i < j and nums[i] > 2 * nums[j].

test Cases:
    # nums = [6, 4, 1, 2, 7] -> 4
    # nums = [1, 3, 2, 3, 1] -> 2
    # Edge case: nums = [1, 2, 3, 4, 5] -> 0

Approaches:
1. Brute Force Approach:
    - Compare every pair of indices i and j.
    - If i < j and nums[i] > 2 * nums[j], increase the reverse-pair count.
2. Optimized Approach:
    - Use merge sort and count valid pairs across sorted halves.
    - Before merging, count pairs while both halves are sorted.
    - Merge the halves and continue recursively.
'''
class BruteForce:
    """ Function to count reverse
    pairs where a[i] > 2 * a[j]"""
    def reversePairs(self, nums):
        
        # Call countPairs with the list and its length
        return self.countPairs(nums, len(nums))
    
    """ Helper function to count pairs
    satisfying the condition a[i] > 2 * a[j]"""
    def countPairs(self, nums, n):
        
        # Initialize count of reverse pairs
        cnt = 0
        
        """ Nested loops to check each
        pair (i, j) where i < j"""
        for i in range(n):
            for j in range(i + 1, n):
                
                """ Check if the condition 
                a[i] > 2 * a[j] holds"""
                if nums[i] > 2 * nums[j]:
                    
                    """ Increment count if
                    condition is satisfied"""
                    cnt += 1
                    
        # Return the total count of reverse pairs
        return cnt

if __name__ == "__main__":
    nums = [6, 4, 1, 2, 7]
    
    # Create an instance of the Solution class
    sol = BruteForce()
    
    cnt = sol.reversePairs(nums)
    
    # Output the result
    print(f"Brute Force - The number of reverse pairs of {nums} is:", cnt)


'''
Complexity Analysis 
Time Complexity: O(N2), where N is size of the given array. For using nested loops here and those two loops roughly run for N times.

Space Complexity: O(1), no extra space is used to solve this problem.
'''

class Optimized:
    def reversePairs(self, nums):
        return self.merge_sort(nums, 0, len(nums) - 1)

    # Merge sort with reverse pair count
    def merge_sort(self, nums, low, high):
        if low >= high:
            return 0

        mid = (low + high) // 2
        cnt = 0
        cnt += self.merge_sort(nums, low, mid)
        cnt += self.merge_sort(nums, mid + 1, high)
        cnt += self.count_pairs(nums, low, mid, high)
        self.merge(nums, low, mid, high)

        return cnt

    # Count reverse pairs across two sorted halves
    def count_pairs(self, nums, low, mid, high):
        right = mid + 1
        cnt = 0

        for i in range(low, mid + 1):
            while right <= high and nums[i] > 2 * nums[right]:
                right += 1
            cnt += right - (mid + 1)

        return cnt

    # Merge function
    def merge(self, nums, low, mid, high):
        temp = []
        left, right = low, mid + 1

        while left <= mid and right <= high:
            if nums[left] <= nums[right]:
                temp.append(nums[left])
                left += 1
            else:
                temp.append(nums[right])
                right += 1

        while left <= mid:
            temp.append(nums[left])
            left += 1
        while right <= high:
            temp.append(nums[right])
            right += 1

        nums[low:high + 1] = temp

# Driver code
nums = [1, 3, 2, 3, 1]
sol = Optimized()
print("Optimized - Reverse pairs:", sol.reversePairs(nums))

'''
Complexity Analysis
Time Complexity: O(2N * logN), where N is size of the given array.
Inside the mergeSort() we call merge() and countPairs() except mergeSort() itself. Now, inside the function countPairs(), though we are running a nested loop, we are actually iterating the left half once and the right half once in total.
That is why, the time complexity is O(N). And the merge() function also takes O(N). The mergeSort() takes O(logN) time complexity. Therefore, the overall time complexity will be O(logN x (N+N)) = O(2NxlogN)

Space Complexity: O(N), as in the merge sort, a temporary array to store elements in sorted order is used.
'''