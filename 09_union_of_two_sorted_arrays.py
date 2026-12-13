'''
This code provides two approaches to find the union of two sorted arrays. The first approach is a brute force method that uses a set to store unique elements from both arrays, while the second approach is an optimized method that takes advantage of the fact that the arrays are sorted.

test Cases:
    # nums1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], nums2 = [2, 3, 4, 4, 5, 11, 12] -> [1,2,3,4,5,6,7,8,9,10,11,12]
    # nums1 = [1, 3], nums2 = [2] -> [1,2,3]
    # nums1 = [0], nums2 = [0] -> [0]
    # nums1 = [1, 2, 3], nums2 = [4, 5, 6] -> [1,2,3,4,5,6]
Approaches:
    1. Brute Force: Use a set to store unique elements from both arrays and then convert the set to a sorted list to get the union.
    2. Optimized: Use two pointers to traverse both arrays simultaneously, adding unique elements to the union list while maintaining the sorted order.
'''



class BruteForce:
    def unionArray(self, nums1, nums2):
        # Using set for storing unique elements
        s = set()
        Union = []

        # Insert all elements of nums1 into the set
        for num in nums1:
            s.add(num)

        # Insert all elements of nums2 into the set
        for num in nums2:
            s.add(num)

        # Convert the set to list to get the union
        for num in sorted(s):  # Sorting for union of sorted arrays
            Union.append(num)

        return Union
        
if __name__ == "__main__":
    # Initialize the arrays (lists in Python)
    nums1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    nums2 = [2, 3, 4, 4, 5, 11, 12]

    # Create an instance of the Solution class
    finder = BruteForce()

    """ Get the union of nums1 and 
    nums2 using the class method"""
    union = finder.unionArray(nums1, nums2)

    print("Brute Force - Union of nums1 and nums2 is:")
    print(" ".join(map(str, union)))

'''
Complexity Analysis 
Time Complexity: O( (M+N)log(M+N) ), at max set can store M+N elements {when there are no common elements and elements in nums1 , nums2 are distntict}. So Inserting M+N th element takes log(M+N) time. Upon approximation across inserting all elements in worst, it would take O((M+N)log(M+N) time.

Space Complexity: O(M+N), considering space of Union Array.
'''

class Optimized:
    def unionArray(self, nums1, nums2):
        union = []#union set

        i, j = 0, 0
        n, m = len(nums1), len(nums2)

        while i < n and j < m:
           #case 1 and 2
            if nums1[i] <= nums2[j]:
                if not union or union[-1] != nums1[i]:
                    union.append(nums1[i])
                i += 1
           #case 3
            else:
                if not union or union[-1] != nums2[j]:
                    union.append(nums2[j])
                j += 1
        
        #if any elements left in nums1
        while i < n:
            if not union or union[-1] != nums1[i]:
                union.append(nums1[i])
            i += 1
        
        #if any elements left in nums2
        while j < m:
            if not union or union[-1] != nums2[j]:
                union.append(nums2[j])
            j += 1
        
        return union

    def main(self):
        nums1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        nums2 = [2, 3, 4, 4, 5, 11, 12]

        # Create an instance of the Solution class
        finder = Optimized()

        # Get union of nums1 and nums2 using class method
        union = finder.unionArray(nums1, nums2)

        print("Optimized - Union of nums1 and nums2 is:")
        print(union)

if __name__ == "__main__":
    Optimized().main()

'''
Complexity Analysis 
Time Complexity: O(M+N), because both the arrays must be traversed once.

Space Complexity: O(M+N), considering the space for returning the output, which in the worst case, can contain all the elements from both arrays.
'''