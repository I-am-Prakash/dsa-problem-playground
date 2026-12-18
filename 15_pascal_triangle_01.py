'''
Title: Pascal Triangle - Element
Description: Given a row r and column c in Pascal's Triangle, return the element at that position.

test Cases:
    # r = 5, c = 3 -> 6
    # r = 4, c = 2 -> 3
    # r = 6, c = 4 -> 15
    # Edge case: r = 1, c = 1 -> 1
Approaches:
1. Binomial Coefficient:
    - Compute C(r - 1, c - 1) with an iterative multiplication and division formula.
'''

# Create a class to replicate the structure
class PascalTriangle_01:
    # Function to print the element in rth row and cth column 
    def pascalTriangleI(self, r, c):
        return self.nCr(r - 1, c - 1)
    
    # Function to calculate nCr
    def nCr(self, n, r):
        # Choose the smaller value for lesser iterations
        if r > n - r:
            r = n - r
        
        # base case
        if r == 1:
            return n
        
        res = 1  # to store the result 
        
        # Calculate nCr using iterative method avoiding overflow 
        for i in range(r):
            res = res * (n - i)
            res = res // (i + 1)
        
        return res  # return the result 

# row number
r = 5 
# col number
c = 3

# Create an instance of the Solution class
sol = PascalTriangle_01()

# Function call to print the element in rth row and cth column 
ans = sol.pascalTriangleI(r, c)

print("Pascal's Triangle - Element at row", r, "and column", c, "is:", ans)

'''
Complexity Analysis:
Time Complexity: O(C), where C is the column number. This is because the loop in the nCr function runs for a total of C times, where C can be as large as N/2.

Space Complexity: O(1), as no extra space is used.
'''