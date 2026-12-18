'''
Title: Pascal Triangle - Row
Description: Given a row number r, return the rth row of Pascal's Triangle.

test Cases:
    # r = 5 -> [1, 4, 6, 4, 1]
    # r = 4 -> [1, 3, 3, 1]
    # r = 6 -> [1, 5, 10, 10, 5, 1]
    # Edge case: r = 1 -> [1]
Approaches:
1. Iterative Row Generation:
    - Start with 1 and use the previous value to compute each next element in the row.
'''

class PascalTriangle_02:
    # Function to return the rth row of Pascal's triangle
    def pascalTriangleII(self, r):
        ans = [0] * r  # to store the answer
        
        # Set the first element of the row as 1
        ans[0] = 1 
        
        # Compute each element in the rth row
        for i in range(1, r):
            ans[i] = (ans[i-1] * (r - i)) // i
        
        return ans  # return the result

# row number
r = 5  

# Create an instance of the Solution class
sol = PascalTriangle_02()  

# Function call to return the rth row of Pascal's triangle
ans = sol.pascalTriangleII(r)

# Output
print(f"Pascal's Triangle 02 - Row {r}: ", end="")
print("Just array:", ans)
print("array -> string concatinated with space", *ans)

'''
Complexity Analysis:
Time Complexity: O(R), where R is the given row number.
A simple loop is used that runs R times and performs constant-time operations in each iteration, resulting in a linear time complexity.

Space Complexity: O(1), as no extra space is used.

Note that if the space used to return the row is considered, the space complexity will be O(R) as the space used to store the row is proportional to the row number.
'''