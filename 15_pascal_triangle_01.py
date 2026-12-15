'''
This code defines a class `PascalTriangle_01` 
that calculates the element at a specific row and column in Pascal's Triangle 
using combinatorial mathematics. 

The `pascalTriangleI` method takes two parameters, `r` (row number) and `c` (column number), 
and returns the value at that position 
by calling the `nCr` method, 

which computes the binomial coefficient.

Pascal's Triangle is a triangular array of the binomial coefficients.
It looks like:
          1
        1   1
      1   2   1
    1   3   3   1
  1   4   6   4   1
1   5  10  10   5   1

test Cases:
    # r = 5, c = 3 -> 6
    # r = 4, c = 2 -> 3
    # r = 6, c = 4 -> 15
Approach:
    1. Use the formula for binomial coefficients to calculate the value at the specified row and column in Pascal's Triangle.
    2. The `nCr` method calculates the binomial coefficient using an iterative approach 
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