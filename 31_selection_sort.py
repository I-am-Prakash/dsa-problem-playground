'''
Title: Selection Sort
Description: Sort an array in ascending order by repeatedly selecting the minimum element
from the unsorted portion and placing it at the start of that portion.

test Cases:
    # nums = [64, 25, 12, 22, 11] -> [11, 12, 22, 25, 64]
    # nums = [5, 1, 4, 2, 8] -> [1, 2, 4, 5, 8]
    # nums = [1, 2, 3, 4] -> [1, 2, 3, 4]

Approaches:
1. Selection Sort:
    - Traverse the unsorted portion of the array.
    - Find the index of the minimum remaining element.
    - Swap it with the element at the start of the unsorted portion.
    - Repeat until every position is sorted.
'''

class Selection:
    def selectionSort(self, nums):
        # Loop through unsorted part 
        # of the array (0 to n-2)
        for i in range(len(nums) - 1):
            ''' Assume current 
            element is minimum '''
            min_index = i

            '''Find actual minimum in 
            unsorted part (i+1 to n-1) '''
            for j in range(i + 1, len(nums)):
                if nums[j] < nums[min_index]:
                    min_index = j

            ''' Swap only if minIndex 
            changed (optimization) '''
            if min_index != i:
                nums[i], nums[min_index] = nums[min_index], nums[i]

        return nums

# Main function to test the selection sort
if __name__ == "__main__":
    solution = Selection()
    nums = [64, 25, 12, 22, 11]
    sorted_nums = solution.selectionSort(nums)
    print("Sorted array:", sorted_nums)

'''
Complexity Analysis  
Time Complexity: O(N2) where N is the length of the input array. The outer loop runs through each element, and the inner loop finds the smallest element in the unsorted portion of the array.

Space Complexity: O(1) as it is an in-place sorting algorithm and does not require additional storage proportional to the input size.
'''