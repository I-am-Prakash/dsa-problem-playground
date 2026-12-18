

'''
Title: First and Last Occurrence
Description: Given a sorted array and a target, return the indices of its first and last occurrences, or [-1, -1] when it is absent.

test Cases:
    # nums = [5, 7, 7, 8, 8, 10], target = 8 -> [3, 4]
    # nums = [5, 7, 7, 8, 8, 10], target = 6 -> [-1, -1]
    # nums = [2, 2, 2], target = 2 -> [0, 2]
    # Edge case: nums = [], target = 1 -> [-1, -1]

Approaches:
1. Linear Search:
    - Traverse the array, recording the first and most recent matching indices.
2. Bound Searches:
    - Find the lower bound and upper bound, then use them to derive the first and last indices.
3. Two Binary Searches:
    - Search separately for the first occurrence and the last occurrence.
'''

class LinearSearch:
    def searchRange(self, nums, target):
        # Initialize variables to store first and last occurrences
        first, last = -1, -1

        # Iterate through the array
        for i in range(len(nums)):
            # Check if current element is the target
            if nums[i] == target:
                if first == -1:
                    first = i  
                last = i  

        # Return the results as a list
        return [first, last]

# Example usage
if __name__ == "__main__":
    nums = [5, 7, 7, 8, 8, 10]
    target = 8

    # Create an instance of the LinearSearch class
    sol = LinearSearch()

    # Function call to find the first and last occurrences
    result = sol.searchRange(nums, target)

    print(f"LinearSearch - The first and last occurrences of{target} are at indices: {result[0]} and {result[1]}")

'''Complexity Analysis: 
Time Complexity: O(N), where N is the size of the given array. This is because we are performing a linear search through the array to find the first and last occurrences of the target element.

Space Complexity: O(1), as we are not using any extra space that grows with the input size. We are only using a few additional variables to store indices and results.'''


class UseBounds:
    def lowerBound(self, nums, target):
        low, high = 0, len(nums) - 1
        ans = len(nums) 

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # If the middle element is greater than
            # or equal to the target element update 
            # the answer as mid and eliminate the right half
            if nums[mid] >= target:
                ans = mid  
                high = mid - 1  

            # If the middle element is smaller than
            # the target element then we eliminate 
            # the left half
            else:
                low = mid + 1 
                
        return ans

    def upperBound(self, nums, target):
        low, high = 0, len(nums) - 1
        ans = len(nums)

        # Applying binary search algorithm
        while low <= high:
            mid = (low + high) // 2

            # If the middle element is greater than
            # the target element update the answer 
            # as mid and eliminate the right half
            if nums[mid] > target:
                ans = mid
                high = mid - 1

            # If the middle element is greater than
            # or equal to the target element 
            # eliminate the right half
            else:
                low = mid + 1

        return ans

    def searchRange(self, nums, target):

        # Function call to find the first occurrence (lower bound)
        firstOcc = self.lowerBound(nums, target)

        # Check if the target is present in the array or not
        if firstOcc == len(nums) or nums[firstOcc] != target:
            return [-1, -1]

        # Function call to find the last occurrence (upper bound)
        lastOcc = self.upperBound(nums, target) - 1

        return [firstOcc, lastOcc]

if __name__ == "__main__":
    nums = [5, 7, 7, 8, 8, 10]
    target = 8

    # Create an instance of the UseBounds class
    sol = UseBounds()

    # Function call to find the first and last occurrences
    result = sol.searchRange(nums, target)

    print("UseBounds - The first and last occurrences are at indices:", result[0], "and", result[1])

'''Complexity Analysis: 
Time Complexity: 2*O(log N), where N is the size of the given array. Both the lowerBound and upperBound functions perform a binary search, which operates in logarithmic time. Thus, the overall time complexity is O(log N).

Space Complexity: O(1), as we are using a constant amount of extra space regardless of the input size. The space used by the variables low, high, mid, and ans does not depend on the size of the input array.'''

class BinarySearch:
    # Function to find the first occurrence of the target
    def firstOccurrence(self, nums, target):
        low, high = 0, len(nums) - 1
        first = -1

        # Applying Binary Search Algorithm
        while low <= high:
            mid = (low + high) // 2

            # If the target element is found, we 
            # update the first variable to mid and
            # eliminate the right half to look for 
            # more smaller index where target is present
            if nums[mid] == target:
                first = mid
                high = mid - 1

            # If middle element is smaller,
            # we eliminate the left half
            elif nums[mid] < target:
                low = mid + 1

            # If middle element is greater,
            # we eliminate the right half
            else:
                high = mid - 1

        return first

    # Function to find the last occurrence of the target
    def lastOccurrence(self, nums, target):
        low, high = 0, len(nums) - 1
        last = -1

        # Applying Binary Search Algorithm
        while low <= high:
            mid = low + (high - low) // 2

            # If the target element is found, we 
            # update the last variable to mid and
            # eliminate the left half to look for 
            # more greater index where target is present
            if nums[mid] == target:
                last = mid
                low = mid + 1

            # If middle element is smaller,
            # we eliminate the left half
            elif nums[mid] < target:
                low = mid + 1

            # If middle element is greater,
            # we eliminate the right half
            else:
                high = mid - 1

        return last

    # Function to find the first and last occurrences of the target
    def searchRange(self, nums, target):

        # Function call to find the first occurence of target
        first = self.firstOccurrence(nums, target)

        # If the target is not present in the array
        if first == -1:
            return [-1, -1]

        # Function call to find the last occurence of target
        last = self.lastOccurrence(nums, target)

        return [first, last]

if __name__ == "__main__":
    nums = [5, 7, 7, 8, 8, 10]
    target = 8

    # Create an instance of the BinarySearch class
    sol = BinarySearch()

    # Function call to find the first and last occurrences
    result = sol.searchRange(nums, target)

    print("BinarySearch - The first and last occurrences are at indices:", result[0], "and", result[1])

'''Complexity Analysis: 
Time Complexity: O(log N), where N is the size of the given array. Both the firstOccurrence and lastOccurrence functions perform a binary search, which operates in logarithmic time. Thus, the overall time complexity is O(log N).

Space Complexity: O(1), as we are using a constant amount of extra space regardless of the input size. The space used by the variables low, high, mid, first, and last does not depend on the size of the input array.'''