'''
This code provides two approaches to 
rotate a given square matrix by 90 degrees clockwise: a brute force approach and an optimized approach.

test Cases:
    # [[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    # [[1, 2], [3, 4]] -> [[3, 1], [4, 2]]
    # [[1]] -> [[1]]
Approach:
    1. Brute Force Approach:
        - Create a new matrix to store the rotated values.
        - Iterate through the original matrix and place each element in its new position in the rotated matrix.
        - Copy the rotated values back to the original matrix.

    2. Optimized Approach:
        - First, transpose the matrix by swapping elements across the diagonal.
        - Then, reverse each row of the transposed matrix to achieve the final rotated matrix.
'''


class BruteForce:
    #Function to rotate the given matrix by 90 degrees clockwise
    
    def rotateMatrix(self, matrix):
        n = len(matrix)
        
        # Initialize new matrix to store rotated values
        rotated = [[0] * n for _ in range(n)]
        
        # Perform rotation logic
        for i in range(n):
            for j in range(n):
                rotated[j][n - i - 1] = matrix[i][j]
        
        # Copy rotated elements back to original matrix
        for i in range(n):
            matrix[i] = rotated[i]

if __name__ == "__main__":
    arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    
    # Create an instance of the Solution class
    sol = BruteForce()
    
    # Rotate the matrix
    sol.rotateMatrix(arr)
    
    # Print the rotated matrix
    print("Brute Force - Rotated Image:")
    for row in arr:
        print(" ".join(map(str, row)))

'''
Complexity Analysis 
Time Complexity: O(N2) +O(N2), to linearly iterate and put elements into dummy matrix and another O(N2) to copy elements of dummy matrix back to original matrix.

Space Complexity: O(N2), to store the elements in the dummy matrix.
'''



class Optimized:
    # Rotate the given matrix by 90 degrees clockwise.
    def rotateMatrix(self, matrix):
        n = len(matrix)
        
        # Transpose the matrix
        for i in range(n):
            for j in range(i):
                # Swap elements across the diagonal
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        # Reverse each row of the matrix
        for i in range(n):
            for j in range(n // 2):
                # Swap elements symmetrically
                matrix[i][j], matrix[i][n - 1 - j] = matrix[i][n - 1 - j], matrix[i][j]

if __name__ == "__main__":
    arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    
    # Create an instance of the Solution class
    sol = Optimized()
    
    # Rotate the matrix
    sol.rotateMatrix(arr)
    
    # Output the rotated matrix
    print("Optimized - Rotated Image:")
    for row in arr:
        print(" ".join(map(str, row)))

'''
Complexity Analysis 
Time Complexity: O(N2) +O(N2), to linearly iterate and find transpose of the matrix and another O(N2) to find the reverse of each row.

Space Complexity: O(1), as no extra space is being used.
'''