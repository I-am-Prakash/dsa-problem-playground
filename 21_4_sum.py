'''
Title: 4 Sum
Description: Given an array and a target, return all unique quadruplets whose sum equals the target.

test Cases:
    # nums = [4, 3, 3, 4, 4, 2, 1, 2, 1, 1], target = 9 -> [[1, 2, 3, 3], [1, 2, 4, 2], [1, 3, 4, 1], [2, 3, 4, 0]]
    # nums = [1, 0, -1, 0, -2, 2], target = 0 -> [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    # nums = [2, 2, 2, 2, 2], target = 8 -> [[2, 2, 2, 2]]
    # nums = [1, 2, 3, 4, 5], target = 10 -> [[1, 2, 3, 4]]
    # Edge case: nums = [2, 2, 2, 2], target = 8 -> [[2, 2, 2, 2]]

Approaches:
1. Brute Force:
    - Check every quadruplet and store unique target-sum results in a set.
2. Hash Set:
    - For each triplet, search for the complement that completes the target sum.
3. Sorted Two Pointers:
    - Sort the array, fix two values, and use two pointers for the remaining pair.
'''


class BruteForce:
    #function to find quadruplets having sum equal to target
    def fourSum(self, nums, target):
        #size of array
        n = len(nums)
        
        #Set to store unique quadruplets
        ans = set()
        
        # Checking all possible quadruplets
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    for l in range(k + 1, n):
                        # Calculate the sum of the current quadruplet
                        sum_val = nums[i] + nums[j] + nums[k] + nums[l]
                        
                        # Check if the sum matches the target
                        if sum_val == target:
                            temp = [nums[i], nums[j], nums[k], nums[l]]
                            # Sort the quadruplet to ensure uniqueness
                            temp.sort()
                            ans.add(tuple(temp))
        
        return list(ans)

if __name__ == "__main__":
    nums = [4, 3, 3, 4, 4, 2, 1, 2, 1, 1]
    target = 9
    
    #Create an instance of Solution class
    sol = BruteForce()
    
    ans = sol.fourSum(nums, target)
    
    # Print the result
    print("The quadruplets are: ")
    for quad in ans:
        print(f"BruteForce fourSum: [{', '.join(map(str, quad))}]")

'''
Complexity Analysis 
Time Complexity: O(N4) for using 4 nested loops, where N is size of the array.

Space Complexity: O(2 x no. of the quadruplets), for using a set data structure and a list to store the quads.
'''

class BetterApproach:
    def fourSum(self, nums, target):
        ans = []
        n = len(nums)
        
        # Set to store unique quadruplets
        st = set()
        
        # Checking all possible quadruplets
        for i in range(n):
            for j in range(i + 1, n):
                # Set to store elements seen so far in the loop
                hashset = set()
                
                for k in range(j + 1, n):
                    # Calculate the fourth element needed to reach target
                    summ = nums[i] + nums[j] + nums[k]
                    fourth = target - summ
                    
                    """ Find if fourth element exists in
                    hashset (complements seen so far)"""
                    if fourth in hashset:
                        
                        # Found a quadruplet that sums up to target
                        temp = sorted([nums[i], nums[j], nums[k], fourth])
                        st.add(tuple(temp))
                    
                    # Insert the kth element into hashset for future checks
                    hashset.add(nums[k])
        
        # Convert set to list (unique quadruplets)
        ans = [list(t) for t in st]
        return ans

if __name__ == "__main__":
    nums = [4, 3, 3, 4, 4, 2, 1, 2, 1, 1]
    target = 9
    
    # Create an instance of Solution class
    sol = BetterApproach()
    
    ans = sol.fourSum(nums, target)
    
    # Print the result
    print("The BetterApproach quadruplets are:")
    for quad in ans:
        print(quad)

'''
Complexity Analysis 
Time Complexity: O(N3xlog(M)), for using 3 nested loops and inside the loops there are some operations on the set data structure which take log(M) time complexity, where N is size of the array, M is number of elements in the set.

Space Complexity: O(2 x no. of the quadruplets)+O(N) for using a set data structure and a list to store the quads. This results in the first term. And the second space is taken by the set data structure we are using to store the array elements. At most, the set can contain approximately all the array elements and so the space complexity is O(N).
'''

class Optimized:
    def fourSum(self, nums, target):
        ans = []
        n = len(nums)
        
        # Sort the input array nums
        nums.sort()
        
        # Iterate through the array to find quadruplets
        for i in range(n):
            # Skip duplicates for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            for j in range(i + 1, n):
                # Skip duplicates for j
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                
                # Two pointers approach
                k = j + 1
                l = n - 1
                
                while k < l:
                    sum_val = nums[i] + nums[j] + nums[k] + nums[l]
                    
                    if sum_val == target:
                        # Found a quadruplet that sums up to target
                        temp = [nums[i], nums[j], nums[k], nums[l]]
                        ans.append(temp)
                        
                        # Skip duplicates for k and l
                        k += 1
                        l -= 1
                        while k < l and nums[k] == nums[k - 1]:
                            k += 1
                        while k < l and nums[l] == nums[l + 1]:
                            l -= 1
                    elif sum_val < target:
                        k += 1
                    else:
                        l -= 1
        
        return ans

if __name__ == "__main__":
    nums = [4, 3, 3, 4, 4, 2, 1, 2, 1, 1]
    target = 9
    
    # Create an instance of Solution class
    sol = Optimized()

    ans = sol.fourSum(nums, target)
    
    # Print the result
    print("The Optimized quadruplets are: ")
    for quad in ans:
        print(quad)


'''
Complexity Analysis 
Time Complexity: O(N3), where N is the size of the given array.
Sorting the array takes O(NlogN) time, and the 3 nested loops take O(N3) time. Thus, the overall time complexity is O(N3) + O(NlogN), which boils down to O(N3).

Space Complexity: O(no. of quadruplets), this space is only used to store the answer. No extra space is used to solve this problem. So, from that perspective, space complexity can be written as O(1).
'''