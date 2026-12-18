

'''
Title: Reverse a String
Description: Reverse the input string in place. The script represents the string as a mutable list of characters.

test Cases:
    # s = ['h', 'e', 'l', 'l', 'o'] -> ['o', 'l', 'l', 'e', 'h']
    # s = ['H', 'a', 'n', 'n', 'a', 'h'] -> ['h', 'a', 'n', 'n', 'a', 'H']
    # Edge case: s = ['x'] -> ['x']

Approaches:
1. Temporary Array:
    - Copy characters into a temporary list in reverse order.
    - Copy the reversed characters back into the input list.
2. Two Pointers:
    - Swap characters at the two ends and move the pointers inward.
'''

class BruteForce:
    # Function to reverse a string
    def reverseString(self, s):
        n = len(s)
        
        # Create a temporary list to store reversed elements
        temp = [None] * n
        
        # Copy elements from original list to temp in reverse order
        for i in range(n):
            temp[i] = s[n - i - 1]
        
        # Copy back the reversed string to original list
        for i in range(n):
            s[i] = temp[i]
        
        return

# Main function
if __name__ == "__main__":
    str_list = ['h', 'e', 'l', 'l', 'o']
    original_str = "".join(str_list)

    # Creating an instance of Solution class
    sol = BruteForce()

    # Function call to reverse the string
    sol.reverseString(str_list)

    print(f"BruteForce - reverse of {original_str} is: ","".join(str_list))

'''Complexity Analysis
Time Complexity: O(N) , where N is the length of the string.
The algorithm iterates once over the string to copy characters into the temporary array and then iterates again to copy them back to the original string.

Space Complexity: O(N)
This is due to the usage of the extra data structure (temporary array), which grows linearly with the size of the input string.'''


class optimized:
    # Function to reverse a string
    def reverseString(self, s):
        start, end = 0, len(s) - 1

        # Until the string is reversed
        while start < end:
            # Swap the characters at start and end
            s[start], s[end] = s[end], s[start]

            # Move the pointers towards the center
            start += 1
            end -= 1

        return

# Main function
if __name__ == "__main__":
    str_list = ['h', 'e', 'l', 'l', 'o']
    original_str = "".join(str_list)

    # Creating an instance of Solution class
    sol = optimized()

    # Function call to reverse the string
    sol.reverseString(str_list)

    print(f"optimized - reverse of {original_str} is: ","".join(str_list))

'''
Complexity Analysis
Time Complexity O(N) - Linear time complexity, where n is the length of the string. The algorithm iterates through half of the string.

SpaceComplexity O(1) - Constant space complexity. The algorithm only uses a few extra variables regardless of the input size.

Note: This same approach can also be implemented using recursion. Recursively, the function can swap the characters at the two ends of the string and then call itself for the substring excluding these ends until the string is reversed.
'''