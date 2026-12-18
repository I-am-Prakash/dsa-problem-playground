
'''
Title: Isomorphic Strings
Description: Determine whether two strings of equal length can be transformed into each other with a one-to-one mapping between their characters. Repeated characters must map consistently, and distinct characters cannot map to the same character.

test Cases:
    # s = "egg", t = "add" -> True
    # s = "foo", t = "bar" -> False
    # s = "paper", t = "title" -> True
    # Edge case: s = "a", t = "a" -> True

Approaches:
1. Last-Seen Position Mapping:
    - Record the most recent index for each character in both strings.
    - At every position, verify that the two characters have matching last-seen positions.
'''

class Solution:
    def isomorphicString(self, s, t):
        # Arrays to store the last seen positions of characters in s and t
        m1, m2 = [0] * 256, [0] * 256
        
        # Length of the string
        n = len(s)
        
        # Iterate through each character in the strings
        for i in range(n):
            # If the last seen positions of the current characters don't match, return false
            if m1[ord(s[i])] != m2[ord(t[i])]:
                return False
            
            # Update the last seen positions
            m1[ord(s[i])] = i + 1
            m2[ord(t[i])] = i + 1
        
        # If all characters match, return true
        return True

# Main method for testing
if __name__ == "__main__":
    solution = Solution()
    s = "egg"
    t = "add"
    if solution.isomorphicString(s, t):
        print("Strings are isomorphic.")
    else:
        print("Strings are not isomorphic.")


'''Complexity Analysis:
Time Complexity: O(N) where N is the length of the input strings, due to the single loop iterating through each character

Space Complexity: O(k) O(1) since the space used by the arrays is constant (256 fixed size) regardless of input size'''