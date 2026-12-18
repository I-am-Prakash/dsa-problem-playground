
'''
Title: Leaders in an Array
Description: Given an array, return all elements that are greater than every element to their right.

test Cases:
    # [1, 2, 5, 3, 1, 2] -> [5, 3, 2]
    # [1, 2, 3, 4, 5] -> [5]
    # [5, 4, 3, 2, 1] -> [5, 4, 3, 2, 1]
    # Edge case: [1] -> [1]

Approaches:
1. Brute Force:
    - Check every element against all elements to its right.
2. Optimized:
    - Scan from right to left and retain elements that exceed the maximum seen so far.
'''

class LeadersInArray:
    # Function to find leaders in an array.
    def leaders(self, nums):
        ans = []

        # Iterate through each element in nums
        for i in range(len(nums)):
            leader = True

            '''Check whether nums[i] is greater
            than all elements to its right'''
            for j in range(i + 1, len(nums)):
                if nums[j] >= nums[i]:
                    '''If any element to the right is greater 
                    or equal, nums[i] is not a leader'''
                    leader = False
                    break

            # If nums[i] is a leader, add it to the ans list
            if leader:
                ans.append(nums[i])

        # Return the leaders
        return ans


# Main method
nums = [1, 2, 5, 3, 1, 2]

# Create an instance of the LeadersInArray class
finder = LeadersInArray()

# Get leaders using class method
ans = finder.leaders(nums)

print("Leaders in the array are: ", end="")
for leader in ans:
    print(leader, end=" ")
print()