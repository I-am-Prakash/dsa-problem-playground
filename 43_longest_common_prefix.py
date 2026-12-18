

'''
Title: Longest Common Prefix
Description: Given a list of strings, return the longest prefix shared by every string, or an empty string if no common prefix exists.

test Cases:
    # strs = ["flower", "flow", "flight"] -> "fl"
    # strs = ["dog", "racecar", "car"] -> ""
    # Edge case: strs = ["alone"] -> "alone"

Approaches:
1. Sort and Compare:
    - Sort the strings lexicographically.
    - Compare the first and last strings; their shared prefix is common to the entire list.
2. Character-by-Character Scan:
    - Use the first string as a reference and compare each character with the others.
    - Stop at the first mismatch or when any string ends.
'''

class BruteForce:
    # Method to find the longest common prefix in a list of strings
    def longestCommonPrefix(self, strs):
        # Edge case: empty list
        if not strs:
            return ""
        
        # Sort the list to get the lexicographically smallest and largest strings
        strs.sort()
        # First string (smallest in sorted order)
        first = strs[0]  
        # Last string (largest in sorted order)
        last = strs[-1]  
        
        # Compare characters of the first and last strings
        ans = []
        for i in range(min(len(first), len(last))):
            # If characters don't match, return the current prefix
            if first[i] != last[i]:
                return ''.join(ans)
            # Append the matching character to the result
            ans.append(first[i])
        
        # Return the longest common prefix found
        return ''.join(ans)

# Test the longestCommonPrefix method
if __name__ == "__main__":
    solution = BruteForce()
    input_strs = ["flower", "flow", "flight"]
    result = solution.longestCommonPrefix(input_strs)
    print("BruteForce - Longest Common Prefix:", result)  # Output: "fl"


'''Complexity Analysis
Time Complexity: O(N * M * log N), where N is the number of strings and M is the maximum length of a string.
The sorting operation takes O(N * M * log N) time because:

Comparing two strings during sort costs up to O(M) (character-by-character comparison).
Sorting does O(N*logN) comparisons.

and the comparison of characters in the first and last strings takes O(M) time, which is dominated by the sorting step making the overall time complexity as O(N * M * logN).
Space Complexity: O(M), as the ans variable can store the length of the prefix which in the worst case will be O(M).'''



class optimized:
    # Method to find the longest common prefix in a list of strings
    def longestCommonPrefix(self, strs):
        # Edge case: empty list
        if not strs:
            return ""
        
        # Traverse character by character using the first string as reference
        for i in range(len(strs[0])):
            
            # Current character from the first string
            ch = strs[0][i]
            
            # Compare this character with the same index in all other strings
            for j in range(1, len(strs)):
                
                # If the current string ends or characters do not match, return prefix
                if i == len(strs[j]) or strs[j][i] != ch:
                    return strs[0][:i]
        
        # If all characters match, the first string itself is the longest common prefix
        return strs[0]

# Test the longestCommonPrefix method
if __name__ == "__main__":
    solution = optimized()
    input_strs = ["flower", "flow", "flight"]
    result = solution.longestCommonPrefix(input_strs)
    print("optimized - Longest Common Prefix:", result)  # Output: "fl"

'''Complexity Analysis
Time Complexity: O(N * M), where N is the number of strings and M is the maximum length of a string. In the worst case, for each character position up to M, we compare that character across all N strings.

Space Complexity: O(1), We only use a few variables for traversal. If you count the returned answer string, then it can be O(M) in the worst case.'''