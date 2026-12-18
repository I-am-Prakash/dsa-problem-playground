'''
Title: 3 Sum
Description: Given an array, return all unique triplets whose sum is zero.

test Cases:
    # nums = [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
    # nums = [0, 0, 0] -> [[0, 0, 0]]
    # nums = [-2, 0, 1, 1, 2] -> [[-2, 0, 2], [-2, 1, 1]]
    # Edge case: nums = [0, 0, 0] -> [[0, 0, 0]]
    
Approaches:
1. Brute Force:
    - Check every triplet and store unique zero-sum results in a set.
2. Hash Set:
    - For each pair, search for the complement that makes the triplet sum to zero.
3. Sorted Two Pointers:
    - Sort the array and use two pointers for each fixed element.
'''


class BruteForce:
    #Function to find triplets having sum equals to target
    def threeSum(self, nums):
        # Set to store unique triplets
        triplet_set = set()

        n = len(nums)

        # Check all possible triplets
        for i in range(n - 2):
            for j in range(i + 1, n - 1):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        # Found a triplet that sums up to target
                        temp = [nums[i], nums[j], nums[k]]
                        
                        """ Sort the triplet to ensure 
                        uniqueness when storing in set"""
                        temp.sort()
                        triplet_set.add(tuple(temp))
        
        # Convert set to list of lists (unique triplets)
        ans = [list(triplet) for triplet in triplet_set]

        #Return the ans
        return ans

if __name__ == "__main__":
    nums = [-1, 0, 1, 2, -1, -4]

    # Create an instance of Solution class
    sol = BruteForce()


    ans = sol.threeSum(nums)

    # Print the result
    for triplet in ans:
        print(f"Brute Force - Three Sum: [{', '.join(map(str, triplet))}]")

'''
Complexity Analyis
Time Complexity: O(N3 x log(no. of unique triplets)), where N is size of the array. Using 3 nested loops & inserting triplets into the set takes O(log(no. of unique triplets)) time complexity. But we are not considering the time complexity of sorting as we are just sorting 3 elements every time.

Space Complexity: O(2 x no. of the unique triplets) for using a set data structure and a list to store the triplets.
'''

class BetterApproach:
    # Function to find triplets having sum equals to 0
    def threeSum(self, nums):
        # Set to store unique triplets
        triplet_set = set()

        n = len(nums)

        # Check all possible triplets
        for i in range(n):
            # Set to store elements seen so far in the loop
            hashset = set()

            for j in range(i + 1, n):
                # Calculate the 3rd element needed to reach target
                third =  - (nums[i] + nums[j])

                """ Find if third element exists in
                 hashset (complements seen so far)"""
                if third in hashset:
                    # Found a triplet that sums up to target
                    temp = [nums[i], nums[j], third]

                    """ Sort the triplet to ensure
                    uniqueness when storing in set"""
                    temp.sort()
                    triplet_set.add(tuple(temp))

                """ Insert the current element 
                into hashset for future checks"""
                hashset.add(nums[j])

        # Convert set to list of lists (unique triplets)
        ans = [list(triplet) for triplet in triplet_set]

        #Return the ans
        return ans

if __name__ == "__main__":
    nums = [-1, 0, 1, 2, -1, -4]

    # Create an instance of BetterApproach class
    sol = BetterApproach()

    ans = sol.threeSum(nums)

    # Print the result
    for triplet in ans:
        print(f"Better Approach - Three Sum: [{', '.join(map(str, triplet))}]")


'''
Complexity Analysis
Time Complexity: O(N2 x log(no. of unique triplets)), where N is size of the array.
Inserting triplets into the set takes O(log(no. of unique triplets)) time complexity. However, we are not considering the time complexity of sorting, as we are only sorting 3 elements each time.
Note: For Java (HashSet), insertion operation takes O(1) time. Thus, the overall time complexity for Java code will be O(N2)

Space Complexity: O(2 x no. of the unique triplets) + O(N) for using a set data structure and a list to store the triplets and extra O(N) for storing the array elements in another set.
'''

class Optimized:
    # Function to find triplets having sum equals to target
    def threeSum(self, nums):

        # List to store the triplets that sum up to target
        ans = []
        
        n = len(nums)
        
        # Sort the input array nums
        nums.sort()
        
        # Iterate through the array to find triplets
        for i in range(n):
            # Skip duplicates
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            # Two pointers approach
            j = i + 1
            k = n - 1
            
            while j < k:
                sum_val = nums[i] + nums[j] + nums[k]
                
                if sum_val < 0:
                    j += 1
                elif sum_val > 0:
                    k -= 1
                else:
                    # Found a triplet that sums up to target
                    temp = [nums[i], nums[j], nums[k]]
                    ans.append(temp)
                    
                    # Skip duplicates
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
        
        return ans

if __name__ == "__main__":
    nums = [-1, 0, 1, 2, -1, -4]
    
    # Create an instance of Optimized class
    sol = Optimized()

    ans = sol.threeSum(nums)
    
    # Print the result
    for triplet in ans:
        print(f"Optimized - Three Sum: [{', '.join(map(str, triplet))}]")

'''
Complexity Analysis
Time Complexity: O(NlogN)+O(N2), where N is size of the array. As the pointer i, is running for approximately N times. And both the pointers j and k combined can run for approximately N times including the operation of skipping duplicates. So the total time complexity will be O(N2).

Space Complexity: O(1), no extra space is used.
'''