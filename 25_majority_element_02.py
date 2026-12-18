'''
Title: Majority Element II
Description: Implementation of three approaches 
-> to find all elements in an array that appear more than n/3 times.

test Cases:
    # arr = [11, 33, 33, 11, 33, 11] -> [11, 33]
    # Edge case: arr = [1, 2, 3, 4] -> []
    # arr = [1, 1, 1, 3, 3, 2, 2, 2] -> [1, 2]
Approaches:
1. Brute Force Approach:
    - For each element in the array, count its occurrences.
    - If the count is greater than n/3 and the element is not already in the result list, add it to the result.
2. Better Approach:
    - Use a hash map to count occurrences of each element.
    - If the count of an element exceeds n/3, add it to the result list.
3. Optimized Approach:
    - Use the Boyer-Moore Voting Algorithm to find potential candidates for majority elements.
    - Validate the candidates by counting their occurrences in the array.
    - Return the candidates that appear more than n/3 times.
'''

class BruteForce:
    # Function to find majority elements in an array
    def majorityElementTwo(self, nums):
        
        # Size of the array
        n = len(nums)
        
        # List of answers
        result = []
        
        for i in range(n):
            """ Checking if nums[i] is not 
            already part of the answer """
            if len(result) == 0 or result[0] != nums[i]:
                
                cnt = 0
                
                for j in range(n):
                    # counting the frequency of nums[i]
                    if nums[j] == nums[i]:
                        cnt += 1
                
                # check if frequency is greater than n/3
                if cnt > (n // 3):
                    result.append(nums[i])
                
            # if result size is equal to 2 break out of loop
            if len(result) == 2:
                break
        
        # return the majority elements
        return result

if __name__ == "__main__":
    arr = [11, 33, 33, 11, 33, 11]
    
    # Create an instance of Solution class
    sol = BruteForce()
    
    ans = sol.majorityElementTwo(arr)
    
    # Print the majority elements found
    print("Brute Force - The majority elements are:", end=" ")
    for it in ans:
        print(it, end=" ")
    print()

'''
Complexity Analysis 
Time Complexity: O(N2), where N is the size of the array. As for every element of the array the inner loop runs for N times.

Space Complexity: O(1) the space used is so small that it can be considered constant.
'''

from collections import defaultdict
from typing import List

class BetterApproach:
    # Function to find majority elements in an array
    def majorityElementTwo(self, nums):
        # Size of the array
        n = len(nums)

        # List of answers
        result = []

        # Declaring a map
        mpp = defaultdict(int)

        # Least occurrence of the majority element
        mini = n // 3 + 1

        # Storing the elements with its occurrence
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1

            # Checking if num is the majority element
            if mpp[num] == mini:
                result.append(num)

            # If result size is equal to 2 break out of loop
            if len(result) == 2:
                break

        # Return the majority elements
        return result

if __name__ == "__main__":
    arr = [11, 33, 33, 11, 33, 11]
    
    # Create an instance of Solution class
    sol = BetterApproach()
    
    ans = sol.majorityElementTwo(arr)
    
    # Print the majority elements found
    print("Better Approach - The majority elements are:", *ans)


'''
Complexity Analysis 
Time Complexity: O(N), where N is size of the given array. For using an unordered map data structure, where insertion in the map takes O(1) time and we are doing it for N elements. On using map instead, the first term will be O(N*logN) for the best and average case and for the worst case, it will be O(N2).

Space Complexity: O(N) for uing a map data structure. A list that stores a maximum of 2 elements is also used, but that space used is so small that it can be considered constant.
'''

class Optimized:
    # Function to find majority elements in an array
    def majorityElementTwo(self, nums):

        # Size of the array
        n = len(nums)

        # Counts for elements el1 and el2
        cnt1, cnt2 = 0, 0
        
        """Initialize Element 1 and 
        Element 2 with INT_MIN value"""
        el1, el2 = float('-inf'), float('-inf')

        """Find the potential candidates using
        Boyer Moore's Voting Algorithm"""
        for num in nums:
            if cnt1 == 0 and el2 != num:
                cnt1 = 1
                # Initialize el1 as num
                el1 = num 
            elif cnt2 == 0 and el1 != num:
                cnt2 = 1
                # Initialize el2 as num
                el2 = num 
            elif num == el1:
                # Increment count for el1
                cnt1 += 1
            elif num == el2:
                # Increment count for el2
                cnt2 += 1 
            else:
                # Decrement count for el1
                cnt1 -= 1 
                 # Decrement count for el2
                cnt2 -= 1

        #Validate the candidates by counting occurrences in nums
        #Reset counts for el1 and el2
        cnt1, cnt2 = 0, 0 
        
        for num in nums:
            if num == el1:
                # Count occurrences of el1
                cnt1 += 1 
            if num == el2:
                 # Count occurrences of el2
                cnt2 += 1

        """ Determine the minimum count
        required for a majority element"""
        mini = n // 3 + 1
        
        # List of answers
        result = []

        """Add elements to the result list
        if they appear more than n/3 times"""
        if cnt1 >= mini:
            result.append(el1)
            
        if cnt2 >= mini and el1 != el2:
            # Avoid adding duplicate if el1 == el2
            result.append(el2)

        # Uncomment the following line if you want to sort the answer list
        # result.sort() # TC --> O(2*log2) ~ O(1);

        #return the majority elements
        return result

if __name__ == "__main__":
    arr = [11, 33, 33, 11, 33, 11]
    
    # Create an instance of Optimized class
    sol = Optimized()
  
    ans = sol.majorityElementTwo(arr)
    
    # Print the majority elements found
    print("Optimized - The majority elements are:", *ans)

'''
Complexity Analysis 
Time Complexity: O(N) + O(N), where N is size of the given array. The first O(N) is to calculate the counts and find the expected majority elements. The second one is to check if the calculated elements are the majority ones or not.

Space Complexity: O(1) for only using a list that stores a maximum of 2 elements. The space used is so small that it can be considered constant.
'''