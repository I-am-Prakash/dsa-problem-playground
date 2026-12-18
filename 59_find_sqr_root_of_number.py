

'''
Title: Find the Square Root of a Number
Description: Given a non-negative integer n, return the floor of its square root.

test Cases:
    # n = 28 -> 5
    # n = 36 -> 6
    # n = 2 -> 1
    # Edge case: n = 0 -> 0
    # Edge case: n = 1 -> 1

Approaches:
1. Linear Search:
    - Check consecutive integers and keep the largest one whose square is at most n.
2. Binary Search:
    - Search the answer space from 1 to n.
    - Move left when the square is too large and right when it is too small.
'''

class Bruteforce:
    """ Function to compute the floor of square root
       of a given integer """
    def floorSqrt(self, n: int) -> int:
        ans = 0
        
        # Linear search in the answer space
        for i in range(1, n + 1):
            val = i * i
            # Check if val is less than or equal to n
            if val <= n:
                ans = i  # Update ans to current value of i
            else:
                break  # Exit loop if val exceeds n
        
        # Return the computed floor of square root
        return ans


def main():
    n = 28
    
    # Create an object of the Bruteforce class
    sol = Bruteforce()
    
    ans = sol.floorSqrt(n)
    
    # Print the result
    print(f"Bruteforce - The floor of square root of {n} is: {ans}")


if __name__ == "__main__":
    main()

'''Complexity Analysis:
Time Complexity:O(N1/2), where N is the given number. Since we are using linear search, and the loop iterates up to sqrt(N) before breaking out.

Space Complexity: As no additional space is used, so the Space Complexity is O(1).'''


class Optimized:
    """ Function to compute the floor of
       square root of a given integer """
    def floorSqrt(self, n: int) -> int:
        low, high = 1, n
        
        # Binary search on the answer space
        while low <= high:
            mid = (high + low) // 2
            val = mid * mid  # Python ints are unbounded
            
            # Check if val equal to n
            if val == n:
                return mid
            elif val < n:
                # Move to the right part
                low = mid + 1
            else:
                # Move to the left part
                high = mid - 1
        
        # Return the floor of square root
        return mid


def main():
    n = 36
    
    # Create an object of the Optimized class
    sol = Optimized()
    
    ans = sol.floorSqrt(n)
    
    # Print the result
    print(f"Optimized - The floor of square root of {n} is: {ans}")


if __name__ == "__main__":
    main()

'''Complexity Analysis: 
Time Complexity:O(logN), where N is the given number. We are basically using the Binary Search algorithm.

Space Complexity: As no additional space is used, so the Space Complexity is O(1).'''