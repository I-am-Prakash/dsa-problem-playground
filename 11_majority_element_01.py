'''
Title: Majority Element
Description: Given an array, return the element appearing more than n/2 times, or -1 when no such element exists.

test Cases:
    # [2, 2, 1, 1, 1, 2, 2] -> 2
    # [3, 3, 4, 2, 4, 4, 2, 4, 4] -> 4
    # Edge case: [1, 2, 3, 4] -> -1 (no majority element)
    # [1, 1, 1, 2, 2] -> 1
Approaches:
1. Brute Force:
    - Count each element with nested loops and check whether its frequency exceeds n/2.
2. Hash Map:
    - Count frequencies and return the element whose count exceeds n/2.
3. Boyer-Moore Voting:
    - Find a candidate and verify its frequency in a second pass.
'''
class BruteForce:
    # Function to find the majority element in an array
    def majorityElement(self, nums):
        
        # Size of the given array
        n = len(nums)
        
        # Iterate through each element of the array
        for i in range(n):
            
            # Counter to count occurrences of nums[i]
            cnt = 0 
            
            # Count the frequency of nums[i] in the array
            for j in range(n):
                if nums[j] == nums[i]:
                    cnt += 1
            
            # Check if frequency of nums[i] is greater than n/2
            if cnt > (n // 2):
                # Return the majority element
                return nums[i]
        
        # Return -1 if no majority element is found
        return -1

if __name__ == "__main__":
    arr = [2, 2, 1, 1, 1, 2, 2]
    
    # Create an instance of Solution class
    sol = BruteForce()
 
    ans = sol.majorityElement(arr)
    
    # Print the majority element found
    print("Brute Force - The majority element is:", ans)

'''
Complexity Analysis 
Time Complexity: O(N2), for nested for loops used, where N is the size of the array

Space Complexity: O(1) as no extra space is used.
'''

class BetterApproach:
    # Function to find the majority element in an array
    def majorityElement(self, nums):
        
        # Size of the given array
        n = len(nums)
        
        # Hash map to store element counts
        mp = {}
        
        # Count occurrences of each element
        for num in nums:
            if num in mp:
                mp[num] += 1
            else:
                mp[num] = 1
        
        """ Iterate through the map to
        find the majority element"""
        for num, count in mp.items():
            if count > n // 2:
                return num
        
        # Return -1 if no majority element is found
        return -1

# Main function to test the Solution class
if __name__ == "__main__":
    arr = [2, 2, 1, 1, 1, 2, 2]
    
    # Create an instance of Solution class
    sol = BetterApproach()
 
    ans = sol.majorityElement(arr)
    
    # Print the majority element found
    print("Better Approach - The majority element is:", ans)

'''
Complexity Analysis 
Time Complexity: O(N), where N is the size of the array.
The code goes through the array once to count frequencies using a hash map (O(N)), then checks the map to find the majority element (O(N) in the worst case). Since these are separate linear operations, the overall time complexity is O(N).

Space Complexity: O(N), for using a map data structure.
'''


class Optimized:
    # Function to find the majority element in an array
    def majorityElement(self, nums):

        # Size of the given array
        n = len(nums)
        
        # Count
        cnt = 0
        
        # Element
        el = 0
        
        # Applying the algorithm
        for num in nums:
            if cnt == 0:
                cnt = 1
                el = num
            elif el == num:
                cnt += 1
            else:
                cnt -= 1
        
        """ Checking if the stored element
        is the majority element"""
        cnt1 = nums.count(el)
        
        # Return element if it is a majority element
        if cnt1 > (n // 2):
            return el
        
        # Return -1 if no such element found
        return -1

# Test the solution with the given example
arr = [2, 2, 1, 1, 1, 2, 2]

# Create an instance of Solution class
sol = Optimized()

ans = sol.majorityElement(arr)

# Print the majority element found
print(f"Optimized - The majority element is: {ans}")


'''
Complexity Analysis 
Time Complexity: O(N) + O(N), where N is size of the given array. The first O(N) is to calculate the count and find the expected majority element. The second one is to check if the expected element is the majority one or not.

Space Complexity: O(1) no extra space used.
'''