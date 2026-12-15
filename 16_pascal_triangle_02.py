'''
This code defines a class `PascalTriangle_02` that contains a method `pascalTriangleII` 
to compute the rth row of Pascal's triangle. 

The method initializes an array `ans` of size `r` with all elements set to 0, 
then sets the first element to 1. It uses a loop to calculate each subsequent element in the row based on the previous element, using the formula for combinations. Finally, it returns the computed row.

test Cases:
    # r = 5 -> [1, 4, 6, 4, 1]
    # r = 4 -> [1, 3, 3, 1]
    # r = 6 -> [1, 5, 10, 10, 5, 1]
Approach:
    1. Initialize an array of size r with all elements set to 0.
    2. Set the first element of the array to 1.
    3. Use a loop to compute each subsequent element in the row based on the previous element using the formula for combinations.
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