'''
Title: Merge Two Sorted Arrays
Description: Merge two sorted arrays into the first array while keeping the elements sorted.

test Cases:
    # nums1 = [-5, -2, 4, 5, 0, 0, 0], m = 4, nums2 = [-3, 1, 8], n = 3
    # Result in nums1 = [-5, -3, -2, 1, 4, 5, 8]
    # nums1 = [1, 2, 3, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3
    # Result in nums1 = [1, 2, 2, 3, 5, 6]
    # Edge case: nums1 = [0], m = 0, nums2 = [1], n = 1 -> [1]

Approaches:
1. Brute Force Approach:
    - Copy elements from both arrays into a temporary merged array.
    - Merge them using two pointers.
    - Copy the merged result back into nums1.
2. Optimized_01 Approach:
    - Swap out-of-order elements between nums1 and nums2.
    - Sort both arrays independently.
    - Copy nums2 elements into the remaining positions of nums1.
3. Optimized_02 Approach:
    - Use the Gap algorithm to compare and swap elements.
    - Continue with progressively smaller gaps until it becomes 1.
    - Copy nums2 elements into nums1.
4. Optimized_03 Approach:
    - Start pointers at the end of nums1's valid section and nums2.
    - Place the larger element at the end of nums1.
    - Continue backward until nums2 is fully placed.
'''

class BruteForce:
    # Function to merge two sorted arrays nums1 and nums2
   def merge(self, nums1, m, nums2, n):
        # Declare a 3rd array and 2 pointers:
        merged = [0] * (m + n)
        left = 0
        right = 0
        index = 0

        """ Insert elements from nums1 and nums2 into
        merged array using left and right pointers """
        while left < m and right < n:
            if nums1[left] <= nums2[right]:
                merged[index] = nums1[left]
                left += 1
            else:
                merged[index] = nums2[right]
                right += 1
            index += 1

        # If right pointer reaches the end of nums2:
        while left < m:
            merged[index] = nums1[left]
            left += 1
            index += 1

        # If left pointer reaches the end of nums1:
        while right < n:
            merged[index] = nums2[right]
            right += 1
            index += 1

        """ Copy elements from merged array
        array back to nums1 """
        for i in range(m + n):
            nums1[i] = merged[i]
            

if __name__ == "__main__":
    nums1 = [-5, -2, 4, 5, 0, 0, 0]
    nums2 = [-3, 1, 8]
    m = 4
    n = 3

    # Create an instance of the BruteForce class
    sol = BruteForce()

    sol.merge(nums1, m, nums2, n)

    # Output the merged arrays
    print("BruteForce - The merged arrays is:")
    print("nums1[] =", nums1)

'''
Complexity Analysis
Time Complexity: O(N+M) + O(N+m), where N and M are the sizes of the given arrays. O(N+M) is for copying the elements from nums1[] and nums2[] to the third array. And another O(N+M) is for filling back nums1[].

Space Complexity: O(N+M) for using an extra array of size N+M.
'''

class Optimized_01:
    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1, m, nums2, n):
        # Pointer for nums1 (end of valid elements)
        left = m - 1
        
        # Pointer for nums2 (beginning of valid elements)
        right = 0
        
        """ Swap the elements until nums1[left]
        is smaller than nums2[right]"""
        while left >= 0 and right < n:
            if nums1[left] > nums2[right]:
                nums1[left], nums2[right] = nums2[right], nums1[left]
                left -= 1
                right += 1
            #break out of loop if nums1[left] > nums2[right]    
            else:
                break
        
        # Sort nums1 from index 0 to m-1
        nums1[:m] = sorted(nums1[:m])
        
        # Sort nums2 from start to end
        nums2.sort()
        
        # Put the elements of nums2 in nums1
        for i in range(m, m + n):
            nums1[i] = nums2[i - m]
    
    # Example usage
    def main(self):
        nums1 = [-5, -2, 4, 5, 0, 0, 0]
        nums2 = [-3, 1, 8]
        m, n = 4, 3
        
        # Create an instance of the Solution class
        sol = Optimized_01()
        
        sol.merge(nums1, m, nums2, n)
        
        # Output the merged arrays
        print("The merged arrays are:")
        print("nums1[] = ", end="")
        print(nums1)
    
# Run main function when the script is executed directly
if __name__ == "__main__":
    Optimized_01().main()

'''
Complexity Analysis 
Time Complexity: O(min(N, M)) + O(N logN) + O(M logM) + O(N), where N and M are the sizes of the given arrays. O(min(N, M)) is for swapping the array elements. And O(N logN) and O(M logM) are for sorting the two arrays. Another O(N) is added to copy the elements from the 2nd list to the 1st list.

Space Complexity: O(1), as no additional space is used apart from the input array. However, auxiliary space used by the sorting function may vary depending on the language/implementation.
'''


class Optimized_02:
    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1, m, nums2, n):
        len = n + m
        gap = (len // 2) + (len % 2)

        while gap > 0:
            left = 0
            right = left + gap
            while right < len:
                
                # When left in nums1[] and right in nums2[]
                if left < m and right >= m:
                    self.swapIfGreater(nums1, nums2, left, right - m)
                # When both pointers in nums2[]
                elif left >= m:
                    self.swapIfGreater(nums2, nums2, left - m, right - m)
                # When both pointers in nums1[]
                else:
                    self.swapIfGreater(nums1, nums1, left, right)
                    
                # Increment the pointers by 1 each
                left += 1
                right += 1
                
            # If gap is equal, break out of the loop
            if gap == 1:
                break
            gap = (gap // 2) + (gap % 2)

        # Copy elements of nums2 into nums1
        for i in range(m, m + n):
            nums1[i] = nums2[i - m]

    # Utility function to swap elements if needed
    def swapIfGreater(self, arr1, arr2, idx1, idx2):
        if arr1[idx1] > arr2[idx2]:
            arr1[idx1], arr2[idx2] = arr2[idx2], arr1[idx1]

if __name__ == "__main__":
    nums1 = [-5, -2, 4, 5, 0, 0, 0]
    nums2 = [-3, 1, 8]
    m, n = 4, 3

    # Create an instance of the Optimized_02 class
    sol = Optimized_02()

    sol.merge(nums1, m, nums2, n)

    # Output the merged arrays
    print("The merged array is:")
    print("nums1[] =", nums1)

'''
Complexity Analysis 
Time Complexity: O((N+M)xlog(N+M)), where N and M are the sizes of the given arrays. The gap is ranging from N+M to 1 and every time the gap gets divided by 2. So, the time complexity of the outer loop will be O(log(N+M)). Now, for each value of the gap, the inner loop can at most run for (N+M) times. So, the time complexity of the inner loop will be O(N+M). So, the overall time complexity will be O((N+M)xlog(N+M)).

Space Complexity: O(1) as no additional space is used apart from the input array.
'''

class Optimized_03:
    # Function to merge two sorted arrays nums1 and nums2
    def merge(self, nums1, m, nums2, n):
        i, j = m - 1, n - 1
        ind = m + n - 1

        # Until all the elements from nums2 are placed
        while j >= 0:
            # If nums1[i] >= nums2[j]
            if i >= 0 and nums1[i] >= nums2[j]:
                # Place the element
                nums1[ind] = nums1[i]

                # Move both indices back by one place
                ind -= 1
                i -= 1
            # Otherwise
            else:
                # Place the element
                nums1[ind] = nums2[j]

                # Move both indices back by one place
                ind -= 1
                j -= 1

if __name__ == "__main__":
    nums1 = [-5, -2, 4, 5, 0, 0, 0]
    nums2 = [-3, 1, 8]
    m, n = 4, 3

    # Create an instance of the Optimized_03 class
    sol = Optimized_03()
    sol.merge(nums1, m, nums2, n)

    # Output the merged arrays
    print("The merged arrays is:")
    print("nums1[] =", *nums1)


'''
Complexity Analysis
Time Complexity: O(N + M), where N and M are the sizes of the given arrays.
Because a single linear traversal is performed from the end of both arrays, with each element being processed at most once.

Space Complexity: O(1), as only couple of variables are used.
'''