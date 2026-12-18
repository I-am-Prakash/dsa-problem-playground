

'''
Title: Valid Anagram
Description: Determine whether two strings contain exactly the same characters with the same frequencies, regardless of order. The counting-array approach in this file expects lowercase English letters.

test Cases:
    # s = "integer", t = "tegerni" -> True
    # s = "rat", t = "car" -> False
    # Edge case: s = "", t = "" -> True

Approaches:
1. Sort and Compare:
    - Check that the lengths match, then compare the sorted characters.
2. Character Frequency Counting:
    - Count each lowercase letter in the first string and decrement counts using the second.
    - The strings are anagrams when all counts return to zero.
'''

class BruteForce:
    def anagramStrings(self, s, t):
        # If lengths are not equal, they cannot be anagrams
        if len(s) != len(t):
            return False
        
        # Sort both strings and compare
        return sorted(s) == sorted(t)

if __name__ == "__main__":
    solution = BruteForce()
    str1 = "INTEGER"
    str2 = "TEGERNI"
    result = solution.anagramStrings(str1, str2)
    print("True" if result else "False")

'''
Complexity Analysis
Time Complexity: O(N log N) due to sorting each string.

Space Complexity: O(1) as no additional data structures are used. Note that for Java, the space complexity will be O(N) due to the creation of additional character arrays. And for Python, the space complexity will be O(N) due to the use of sorted() function, which creates a new string to hold the sorted string.
'''

class Optimized:
    def anagramStrings(self, s, t):
        # Edge Cases
        if len(s) != len(t):
            return False

        # To store the count of each character
        count = [0] * 26

        # Count occurrence of each character in first string 
        for c in s:
            count[ord(c) - ord('a')] += 1

        # Decrement the count for each character in the second string
        for c in t:
            count[ord(c) - ord('a')] -= 1

        # Check for count of every character
        for i in count:
            # If the count is not zero
            if i != 0:
                return False # Return false

        # Otherwise strings are anagram
        return True

if __name__ == "__main__":
    str1 = "integer"
    str2 = "tegerni"

    # Creating an instance of Optimized class
    sol = Optimized()

    '''Function call to find out 
    whether two strings are anagram'''
    result = sol.anagramStrings(str1, str2)

    # Output 
    if result:
        print("Optimized - The given strings are anagrams.")
    else:
        print("The given strings are not anagrams.")

'''Complexity Analysis:
Time Complexity: O(N), where N is the length of the string

Space Complexity: O(1), as there is always a constant-size array (of length 26) used to store the frequencies that does not depend on the length of the strings.

'''