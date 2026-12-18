'''
Title: Linear Search
Description: Given an array and a target, return the index of the first occurrence of the target, or -1 when it is absent.

test Cases:
    # nums = [1, 2, 3, 4, 5], target = 3 -> 2
    # nums = [1, 2, 3, 4, 5], target = 6 -> -1
    # Edge case: nums = [], target = 3 -> -1
    # Edge case: nums = [3], target = 3 -> 0

Approaches:
1. Linear Search:
    - Check each element from left to right until the target is found.
'''

def linearSearch(nums, target):
    if nums==[]:
        return -1
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1

print(f'linearSearch([1, 2, 3, 4, 5], 3): {linearSearch([1, 2, 3, 4, 5], 3)}')