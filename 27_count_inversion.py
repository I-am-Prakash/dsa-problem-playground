'''
Title: Count Inversions in an Array.
Description: Given an array of integers, count the number of inversions in the array. 
An inversion is a pair of indices (i, j) such that i < j and arr[i] > arr[j].

test Cases:
    # nums = [5, 4, 3, 2, 1] -> 10
    # nums = [1, 20, 6, 4, 5] -> 5
    # nums = [9,5,4,2] -> 6
    # Edge case: nums = [1, 2, 3, 4, 5] -> 0

Approaches:
1. Brute Force Approach:
    - Compare every pair of indices i and j.
    - If i < j and nums[i] > nums[j], increase the inversion count.
2. Optimized Approach:
    - Use a modified merge sort.
    - Count inversions while merging the left and right sorted halves.
    - Add the number of remaining left-half elements whenever a right-half element is smaller.
'''

class BruteForce:
    # Function to find number of inversions in an array
     def numberOfInversions(self, nums):
        
        # Size of the array
        n = len(nums)

        # Count the number of pairs
        cnt = 0

        for i in range(n):
            for j in range(i + 1, n):
                
                """ If nums[i] is greater than 
                nums[j], increase count by 1"""
                if nums[i] > nums[j]:
                    cnt += 1

        # Return the count of inversions
        return cnt

# Main function
if __name__ == "__main__":
    nums = [5, 4, 3, 2, 1]
    
    # Create an instance of Solution class
    sol = BruteForce()

    result = sol.numberOfInversions(nums)
    
    # Print the number of inversions found
    print(f"Brute Force - The number of inversions in {nums}: {result}")

'''
Complexity Analysis 
Time Complexity: O(N2), for using 2 nested loops, where N is the size of the array.

Space Complexity: O(1), no extra space is used.
'''

class Optimized:
    
    # Merge function to count 
    # inversions and merge sorted halves
    def merge(self, arr, low, mid, high):
        
        # Temporary array for merging
        temp = []
        
        # Starting indices of left and right halves
        left = low
        right = mid + 1

        # Count variable to count the pairs
        cnt = 0

        # Merge sorted halves into temp array
        while left <= mid and right <= high:
            if arr[left] <= arr[right]:
                
                temp.append(arr[left])
                left += 1
                
            else:
                temp.append(arr[right])
                
                # Count inversions
                cnt += (mid - left + 1)
                
                right += 1

        # Copy remaining elements of left half
        while left <= mid:
            temp.append(arr[left])
            left += 1

        # Copy remaining elements of right half
        while right <= high:
            temp.append(arr[right])
            right += 1

        # Copy elements from temp 
        # array back to original array
        for i in range(low, high + 1):
            arr[i] = temp[i - low]
        
        # Return the count of inversions
        return cnt

    # Merge sort function to recursively sort and count inversions
    def mergeSort(self, arr, low, high):
        cnt = 0
        if low < high:
            mid = low + (high - low) // 2
            
            # Sort left half
            cnt += self.mergeSort(arr, low, mid)
            
            # Sort right half
            cnt += self.mergeSort(arr, mid + 1, high)
            
            # Merge and count inversions
            cnt += self.merge(arr, low, mid, high)
        return cnt
    
    # Function to find number of inversions in an array
    def numberOfInversions(self, nums):
        
        # Size of the array
        n = len(nums)

        # Count the number of pairs
        return self.mergeSort(nums, 0, n - 1)

if __name__ == "__main__":
    nums = [5, 4, 3, 2, 1]

    # Create an instance of Solution class
    sol = Optimized()

    result = sol.numberOfInversions(nums)

    # Print the number of inversions found
    print(f"Optimized - The number of inversions in {nums}: {result}")

'''
Complexity Analysis 
Time Complexity: O(NxlogN), where N is size of the given array. We are not changing the merge sort algorithm except by adding a variable to it. So, the time complexity is as same as the merge sort.

Space Complexity: O(N), in the merge sort there is use a temporary array to store elements in sorted order.
'''




