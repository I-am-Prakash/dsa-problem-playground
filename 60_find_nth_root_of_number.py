

'''
Title: Find the Nth Root of a Number
Description: Given positive integers N and M, return the integer Nth root of M if it exists; otherwise, return -1.

test Cases:
    # N = 3, M = 27 -> 3
    # N = 2, M = 16 -> 4
    # N = 3, M = 26 -> -1
    # Edge case: N = 1, M = 10 -> 10
    # Edge case: N = 4, M = 1 -> 1

Approaches:
1. Linear Search:
    - Check each candidate from 1 to M by exponentiating it to N.
    - Stop when the power equals M or exceeds it.
2. Binary Search:
    - Search candidates from 1 to M.
    - Compare mid raised to N with M and narrow the search space.
    - Stop early when the power exceeds M to avoid unnecessary calculations.
'''

class BruteForce:
    """ Function to calculate power using
    exponentiation by squaring method"""
    def Pow(self, b, exp):
        ans = 1
        base = b
        
        # Exponentiation by squaring method
        while exp > 0:
            if exp % 2 == 1:
                exp -= 1
                ans *= base
            else:
                exp //= 2
                base *= base
        return ans

    """ Function to find the nth root
    root of m using linear search"""
    def NthRoot(self, N: int, M: int) -> int:
        # Linear search on the answer space
        for i in range(1, M + 1):
            val = self.Pow(i, N)

            """ Check if the computed
            value is equal to M"""
            if val == M:
                # Return the root value
                return i
            elif val > M:
                break
        # Return -1 if no root found
        return -1

# Driver code
if __name__ == "__main__":
    n, m = 3, 27
    
    # Create an object of the Solution class
    sol = BruteForce()
    
    ans = sol.NthRoot(n, m)
    
    # Print the result
    print(f"BruteForce - The answer is: {ans}")

'''Complexity Analysis:
Time Complexity: O(N*logN)
The for loop runs takes O(M) time and calculating Pow(x, N) takes O(logN) time. However, since the for loop breaks as soon as the result of Pow(x, N) becomes greater than the M, thus, the for loops actually runs only for N iterations making overall complexity as O(N*logN).

Space Complexity: O(1), as there are only a couple of variables used.'''


class Optimized:
    # Helper function to check mid^N compared to M
    def helperFunc(self, mid, n, m):
        ans, base = 1, mid

        while n > 0:
            if n % 2 == 1:
                ans *= base
                if ans > m:
                    return 2  # Early exit
                n -= 1
            else:
                n //= 2
                base *= base
                if base > m:
                    return 2
        
        if ans == m:
            return 1
        return 0

    # Function to find the Nth root of M using Binary Search
    def NthRoot(self, N, M):
        low, high = 1, M
        
        while low <= high:
            mid = (low + high) // 2
            midN = self.helperFunc(mid, N, M)
            
            if midN == 1:
                return mid  # Found exact root
            elif midN == 0:
                low = mid + 1  # Move right
            else:
                high = mid - 1  # Move left
        
        return -1  # No integer root found

# Test case
n, m = 3, 27
sol = Optimized()
ans = sol.NthRoot(n, m)
print("Optimized - The answer is:", ans)

'''Complexity Analysis:
Time Complexity: O(logM * logN)
The binary search on the search space (of size M) takes O(logM) and the helper function takes O(logN) taking overall O(logM * logN).

Space Complexity: O(1), as there are only a couple of variables used.'''