

'''
Title: Rotated String
Description: Check whether goal can be formed by rotating s some number of positions while preserving character order.

test Cases:
    # s = "abcde", goal = "cdeab" -> True
    # s = "abcde", goal = "abced" -> False
    # Edge case: s = "", goal = "" -> True

Approaches:
1. Try Every Rotation:
    - Generate each possible rotation of s and compare it with goal.
2. Concatenation Check:
    - If lengths match, check whether goal occurs in s concatenated with itself.
'''

class BruteForce:
    def rotateString(self, s, goal):
   # Strings must be same length to be rotations of each other
        if len(s) != len(goal):
            return False  
        # Try all possible rotations of s
        for i in range(len(s)):
            rotated = s[i:] + s[:i]  # Create a new rotation
            if rotated == goal:
                return True  
        return False  

# Test cases
sol = BruteForce()
print(sol.rotateString("abcde", "cdeab"))  # Output: True
print(sol.rotateString("abcde", "abced"))  # Output: False

'''Complexity Analysis
Time Complexity O(N^2) Generate N rotations and each comparison takes O(N) time.

Space Complexity O(N) for the space needed to store each rotated string. '''


class Optimized:
# Strings must be of the same length to be rotations of each other
    def rotateString(self, s, goal):
        if len(s) != len(goal):
            return False  
        doubled_s = s + s  # Concatenate s with itself
        return goal in doubled_s  # Check if goal is a substring of s + s

# Test cases
sol = Optimized()
print(sol.rotateString("abcde", "cdeab")) 
print(sol.rotateString("abcde", "abced"))

'''Complexity Analysis
Time Complexity O(N) , because checking for a substring in s + s is linear in time.

Space Complexity O(N) for the space needed to store the concatenated string s + s.'''