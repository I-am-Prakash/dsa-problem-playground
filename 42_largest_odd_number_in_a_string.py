

'''
Title: Largest Odd Number in a String
Description: Find the largest-valued odd-number substring that can be obtained by removing zero or more digits from the beginning of the given non-negative integer string.

test Cases:
    # s = "50472" -> "5047"
    # Edge case: s = "4206" -> ""
    # s = "35427" -> "35427"

Approaches:
1. Scan from the Right:
    - Find the rightmost odd digit; the prefix ending there is the largest possible odd substring.
    - Remove leading zeroes from that prefix before returning it.
'''

class Solution:
    # Function to find the largest odd number 
    # that is a substring of given string 
    def largeOddNum(self, s):
        ind = -1
        n = len(s)
        
        # Iterate through the string from the end to beginning
        for i in range(n):
            # Break if an odd digit is found
            if (int(s[n-i-1]) % 2) == 1:
                ind = n-i-1
                break
        
        # Skipping any leading zeroes
        i = 0
        while i <= ind and s[i] == '0':
            i += 1
        
        # Return the largest odd number substring
        return s[i:ind + 1]

# Driver code
solution = Solution()
num = "50472"
result = solution.largeOddNum(num)
print("Largest odd number:", result)

'''
Complexity Analysis
Time Complexity: O(N), The loop runs once through the string of length N.

Space Complexity: O(N), The auxiliary space used is O(1) but if the space for returned string is considered (which will be O(N) in the worst case), the overall space complexity comes out to be O(N).
'''