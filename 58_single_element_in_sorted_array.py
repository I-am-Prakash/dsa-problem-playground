


'''
Title: Single Element in a Sorted Array
Description: Given a sorted array where every element appears exactly twice except one element, return the element that appears once.

test Cases:
    # nums = [1, 1, 2, 2, 3, 3, 4] -> 4
    # nums = [1, 1, 2, 2, 3] -> 3
    # nums = [1, 2, 2] -> 1
    # Edge case: nums = [1] -> 1
    # Edge case: nums = [1, 1, 2] -> 2

Approaches:
1. Hash Map:
    - Count each value's frequency and return the value whose frequency is one.
2. Neighbor Comparison:
    - Check each index against its adjacent values and return the element that has no equal neighbor.
3. XOR:
    - XOR every element; equal pairs cancel out and leave the single element.
4. Binary Search:
    - Use the pairing pattern to decide whether the single element lies in the left or right half.
'''

class Bruteforce:
    """ Function to find the single non
        duplicate element in a sorted array """
    def singleNonDuplicate(self, nums):
        hash_map = {}
        for num in nums:
            hash_map[num]= hash_map.get(num,0)+1
        for num,freq in hash_map.items():
            if freq == 1:
                return num
        return -1

if __name__ == "__main__":
    nums = [1, 1, 2, 2, 3, 3, 4]
    
    # Create an object of the Solution class.
    sol = Bruteforce()
    
    ans = sol.singleNonDuplicate(nums)
    
    # Print the result.
    print("Bruteforce - The single element is:", ans)


'''Complexity Analysis: 
Not leveraging the fact of array sorted
Time Complexity:O(N)+O(N) = O(2N), where N is size of the array. As the array is being traversed only once using a single loop.

Space Complexity: O(N) hashmap storing number and it's frequency.'''


class BetterApproach_01:
    """ Function to find the single non
        duplicate element in a sorted array """
    def singleNonDuplicate(self, nums):
        n = len(nums)  # Size of the array.
        
        """ If array has only one element
            return it immediately."""
        if n == 1:
            return nums[0]

        """ Traverse through the array to find 
            the single non-duplicate element."""
        for i in range(n):
            # Check for the first index.
            if i == 0:
                if nums[i] != nums[i + 1]:
                    return nums[i]
            # Check for the last index.
            elif i == n - 1:
                if nums[i] != nums[i - 1]:
                    return nums[i]
            # Check for any other index.
            else:
                if nums[i] != nums[i - 1] and nums[i] != nums[i + 1]:
                    return nums[i]

        """ Dummy return statement,
            should never reach here."""
        return -1

if __name__ == "__main__":
    nums = [1, 1, 2, 2, 3, 3, 4]
    
    # Create an object of the Solution class.
    sol = BetterApproach_01()
    
    ans = sol.singleNonDuplicate(nums)
    
    # Print the result.
    print("BetterApproach_01 - The single element is:", ans)


'''Complexity Analysis: 
Time Complexity:O(N), where N is size of the array. As the array is being traversed only once using a single loop.

Space Complexity: As no additional space is used, so the Space Complexity is O(1).'''


class BetterApproach_02:
    """ Function to find the single non
        duplicate element in a sorted array """
    def singleNonDuplicate(self, nums):
        n = len(nums)  # Size of the array.
        
        """ XOR all the elements to find 
            the single non-duplicate element. """
        ans = 0
        for num in nums:
            ans ^= num
        
        """ Return the single non 
            duplicate element found. """
        return ans

if __name__ == "__main__":
    nums = [1, 1, 2, 2, 3, 3, 4]
    
    # Create an object of the BetterApproach_02 class.
    sol = BetterApproach_02()
    
    ans = sol.singleNonDuplicate(nums)
    
    # Print the result.
    print("BetterApproach_02 - The single element is:", ans)

'''Complexity Analysis: 
Time Complexity:O(N), where N is size of the array. As the array is being traversed only once using a loop.

Space Complexity: As no additional space is used, so the Space Complexity is O(1).'''


class Optimized:
    """ Function to find the single non 
        duplicate element in a sorted array """
    def singleNonDuplicate(self, nums):
        n = len(nums) # Size of the array.

        # Edge cases:
        if n == 1:
            return nums[0]
        if nums[0] != nums[1]:
            return nums[0]
        if nums[n - 1] != nums[n - 2]:
            return nums[n - 1]

        low, high = 1, n - 2
        while low <= high:
            mid = (low + high) // 2

            # If nums[mid] is the single element:
            if nums[mid] != nums[mid + 1] and nums[mid] != nums[mid - 1]:
                return nums[mid]

            # We are in the left part:
            if (mid % 2 == 1 and nums[mid] == nums[mid - 1]) or (mid % 2 == 0 and nums[mid] == nums[mid + 1]):
                # Eliminate the left half:
                low = mid + 1
            # We are in the right part:
            else:
                # Eliminate the right half:
                high = mid - 1

        # Dummy return statement:
        return -1

nums = [1, 1, 2, 2, 3, 3, 4]

# Create an instance of the Optimized class.
sol = Optimized()

ans = sol.singleNonDuplicate(nums)

# Print the result.
print(f"Optimized - The single element is: {ans}")

'''Complexity Analysis: 
Time Complexity:O(logN), N is size of the given array. We are basically using the Binary Search algorithm.

Space Complexity: As no additional space is used, so the Space Complexity is O(1)'''