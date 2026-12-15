'''
This code defines a class `PascalTriangle_03` that generates Pascal's Triangle up to a specified number of rows. It includes two main methods:
1. `generateRow(row)`: This method generates a single row of Pascal's Triangle based on the row number provided. It uses the combinatorial formula to compute each element in the row.
2. `pascalTriangleIII(n)`: This method generates the entire Pascal's Triangle up to `n` rows by calling the `generateRow` method for each row and storing the results in a list.

test Cases:
    # n = 5 -> [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    # n = 4 -> [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
Approach:
    1. Use the combinatorial formula to compute each element in a row of Pascal's Triangle.
    2. Generate each row up to `n` and store them in a list to form the complete triangle.
'''

class PascalTriangle_03:
    # Function to generate a single row of Pascal's Triangle
    def generateRow(self, row):
        ans = 1
        ansRow = []
        
        # Inserting the 1st element
        ansRow.append(1)

        # Calculate the rest of the elements
        for col in range(1, row):
            ans = ans * (row - col)
            ans = ans // col
            ansRow.append(ans)
        
        return ansRow  # Return the computed row

    # Function to generate Pascal's Triangle up to n rows
    def pascalTriangleIII(self, n):
        pascalTriangle = []

        # Compute the entire Pascal's Triangle
        for row in range(1, n + 1):
            pascalTriangle.append(self.generateRow(row))
        
        #return the pascalTriangle
        return pascalTriangle


if __name__ == "__main__":
    n = 5
    sol = PascalTriangle_03()

    # Generate Pascal's Triangle with n rows
    pascalTriangle = sol.pascalTriangleIII(n)

    # Output the Pascal's Triangle
    for row in pascalTriangle:
        for element in row:
            print(element, end=" ")
        print()


'''
Complexity Analysis
Time Complexity: O(N2), generating each row takes linear time relative to its size, and there are N rows, leading to a total time complexity of O(N2).

Space Complexity: O(N2), storing the entire Pascal's Triangle requires space proportional to the sum of the first N natural numbers, resulting in O(N2) space complexity.
'''