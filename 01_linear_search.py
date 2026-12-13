def linearSearch(nums, target):
    if nums==[]:
        return -1
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1

print(f'linearSearch([1, 2, 3, 4, 5], 3): {linearSearch([1, 2, 3, 4, 5], 3)}')