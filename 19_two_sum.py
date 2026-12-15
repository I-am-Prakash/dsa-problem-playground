'''
This code implements three different approaches to solve the "Two Sum" problem, 
which involves finding two indices in an array 
such that their corresponding elements sum up to a given target value.

test Cases:
    # nums = [2, 6, 5, 8, 11], target = 14 -> [1, 3]
    # nums = [1, 2, 3, 4, 5], target = 9 -> [3, 4]
    # nums = [3, 2, 4], target = 6 -> [1, 2]

Approach:
    1. Brute Force Approach:
        - Use two nested loops to check all pairs of elements in the array.
        - If a pair sums up to the target, return their indices.

    2. Better Approach:
        - Use a hash map (dictionary) to store elements and their indices.
        - For each element, check if the complement (target - current element) exists in the hash map.
        - If it exists, return the indices of the current element and its complement.

    3. Optimized Approach:
        - Create a list of tuples containing elements and their original indices.
        - Sort this list based on the elements.
        - Use two pointers to find two numbers that sum up to the target.
        - Return their original indices.
'''


class BruteForce:
    """
    Function to find two indices in the array `nums`
    such that their elements sum up to `target`.
    """
    def twoSum(self,nums, target):
        
        n = len(nums)
        # Create ans list to store the indices
        ans = [0, 0]
        for i in range(n):
            for j in range(i + 1, n):
                
                """If nums[i] + nums[j] is equal to target
                put i and j in ans"""
                if nums[i] + nums[j] == target:
                    ans[0] = i
                    ans[1] = j
                    return ans
        
        # Return [-1, -1] if no such pair is found
        return [-1, -1]

if __name__ == "__main__":
    n = 5
    nums = [2, 6, 5, 8, 11]
    target = 14
    
    # Create an instance of the BruteForce class
    sol = BruteForce()
    
    # Call the twoSum method to find the indices
    ans = sol.twoSum(nums, target)
    
    # Print the result
    print(f"Brute Force - Two Sum {target}: [{ans[0]}, {ans[1]}]")

'''
Complexity Analysis 
Time Complexity:O(N 2), For using two nested loops to traverse the array, where N is the length of that array.

Space Complexity: O(1), not using extra space.
'''


class BetterApproach:
    """ Function to find two indices in the array `nums`
       such that their elements sum up to `target`.
    """
    def twoSum(self, nums, target):
        # Dictionary to store (element, index) pairs
        mpp = {}
        
        # Length of the nums list
        n = len(nums)
        
        for i in range(n):
            # Current number in the list
            num = nums[i]
            
            # Number needed to reach the target
            more_needed = target - num

            # Check if complement exists in dictionary
            if more_needed in mpp:
                """ Return the indices of the two
                numbers that sum up to target"""
                return [mpp[more_needed], i]

            """Store current number and 
            its index in dictionary"""
            mpp[num] = i
        
        # If no such pair found, return [-1, -1]
        return [-1, -1]


if __name__ == "__main__":
    nums = [2, 6, 5, 8, 11]
    target = 14

    # Create an instance of BetterApproach class
    sol = BetterApproach()
    
    # Call the twoSum method from BetterApproach class
    ans = sol.twoSum(nums, target)

    # Print the result
    print(f"Better Approach - Two Sum {target}: [{ans[0]}, {ans[1]}]")

'''
Complexity Analysis 
Time Complexity:O(N), where N is the size of the array. The loop runs N times in the worst case and searching in a hashmap takes O(1) generally. So the time complexity is O(N).

Note:In the worst case(which rarely happens), the unordered_map takes O(N) to find an element. In that case, the time complexity will be O(N2). If we use map instead of unordered_map, the time complexity will be O(N* logN) as the map data structure takes logN time to find an element.

Space Complexity: O(N) for using the map data structure.
'''



class Optimized:
    """ Function to find two indices in the array `nums`
       such that their elements sum up to `target`.
    """
    def twoSum(self, nums, target):
        # Size of the nums array
        n = len(nums)
        
        # List to store indices of two numbers
        ans = [-1, -1]
        
        # 2D list to store [element, index] pairs
        eleIndex = []
        for i in range(len(nums)):
            eleIndex.append([nums[i], i])
        
        """ Sort eleIndex by the first
        element in ascending order"""
        eleIndex.sort(key=lambda x: x[0])

        """ Two pointers: one starting 
         from left and one from right"""
        left, right = 0, n - 1

        while left < right:
            """ Calculate sum of elements
            at left and right pointers"""
            sum_val = eleIndex[left][0] + eleIndex[right][0]

            if sum_val == target:
                
                """ If sum equals target,
                store indices and return"""
                ans[0] = eleIndex[left][1]
                ans[1] = eleIndex[right][1]
                return ans
                
            elif sum_val < target:
                
                """ If sum is less than target,
                move left pointer to the right"""
                left += 1
                
            else:
                
                """ If sum is greater than target,
                move right pointer to the left"""
                right -= 1

        # If no such pair found, return [-1, -1]
        return ans

if __name__ == "__main__":
    nums = [2, 6, 5, 8, 11]
    target = 14

    # Create an instance of Optimized class
    sol = Optimized()

    ans = sol.twoSum(nums, target)

    # Print the result
    print(f"Optimized Approach - Two Sum {target}: [{ans[0]}, {ans[1]}]")


'''
Complexity Analysis 
Time Complexity: O(N) + O(N*logN), where N is size of the array. As the loop will run at most N times & sorting the array will take N * logN time complexity.

Space Complexity: O(N), because of the external data structure created to store the array elements along with their indices
'''