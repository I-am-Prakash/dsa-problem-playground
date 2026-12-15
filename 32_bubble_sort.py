'''
Title: Bubble Sort
Description: Sort an array in ascending order by repeatedly comparing adjacent elements
and swapping them whenever they are out of order.

test Cases:
    # nums = [7, 4, 1, 5, 3] -> [1, 3, 4, 5, 7]
    # nums = [3, 2, 1] -> [1, 2, 3]
    # nums = [1, 2, 3, 4] -> [1, 2, 3, 4]

Approaches:
1. Bubble Sort:
    - Traverse the array from the end toward the beginning.
    - Compare adjacent elements and swap if they are out of order.
    - Track whether a swap occurred in the pass.
    - Stop early if no swaps occur.
'''

class Bubble:
     # Bubble Sort Function
    def bubbleSort(self, nums):
        n = len(nums)
        # Traverse through the array
        for i in range(n - 1, -1, -1):
            # Track if swaps are made
            isSwapped = False
            for j in range(i):
                # Swap if next element is smaller
                if nums[j] > nums[j + 1]:
                    nums[j], nums[j + 1] = nums[j + 1], nums[j]
                    isSwapped = True
            ''' Break out of loop
             if no swaps done'''
            if not isSwapped:
                break
        return nums

# Main function
if __name__ == "__main__":
    # Create an instance of solution class
    solution = Bubble()

    nums = [7, 4, 1, 5, 3]

    print("Array Before Using Bubble Sort:", nums)

    # Function call for Bubble Sort
    sorted_nums = solution.bubbleSort(nums)

    print("Array After Using Bubble Sort:", sorted_nums)

'''
Complexity Analysis:  
Time Complexity: O(N2) for the worst and average cases and O(N) for the best case. Here, N is the size of the array.

Space Complexity: O(1), because Bubble Sort is an in-place sorting algorithm, meaning it only requires a constant amount of extra space for its operations, regardless of the size of the input array.
'''