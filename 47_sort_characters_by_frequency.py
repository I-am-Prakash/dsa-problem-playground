

'''
Title: Sort Characters by Frequency
Description: Return the distinct lowercase English letters in s ordered by descending frequency; characters with equal frequencies appear in alphabetical order.

test Cases:
    # s = "tree" -> ['e', 'r', 't']
    # s = "cccaaa" -> ['a', 'c']
    # Edge case: s = "" -> []

Approaches:
1. Frequency Counting and Sorting:
    - Count occurrences of each lowercase letter.
    - Sort by frequency descending, then alphabetically ascending.
    - Return each present character once in that order.
'''

class Solution:
    def frequencySort(self, s):
        # Frequency array for characters 'a' to 'z'
        freq = [(0, chr(i + ord('a'))) for i in range(26)]

        # Count frequency of each character
        for ch in s:
            index = ord(ch) - ord('a')
            freq[index] = (freq[index][0] + 1, ch)

        # Sort by frequency (descending) and alphabetically (ascending)
        print(f"frequency before sorting {freq}")
        freq.sort(key=lambda x: (-x[0], x[1]))
        print(f"frequency After sorting {freq}")


        # Collect characters with non-zero frequency
        result = [ch for f, ch in freq if f > 0]
        return result

# Main method to test the function
if __name__ == "__main__":
    sol = Solution()
    s = "tree"
    result = sol.frequencySort(s)
    print(result)

'''Complexity Analysis
Time Complexity: The time complexity of this solution is O(n + k log k) where n is the length of the string and k is the constant 26 for the alphabet

Space Complexity: The space complexity is O(k), where k is the constant 26 for the frequency array.'''