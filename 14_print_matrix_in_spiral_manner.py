'''
This code defines a class `SpiralMatrix` that contains a method `spiralOrder` 
to print the elements of a given 2D matrix in spiral order. 

The method uses four pointers (`top`, `bottom`, `left`, and `right`) to keep track of the boundaries of the matrix as it traverses it in a spiral manner. The elements are collected in a list `ans`, which is returned at the end.

test Cases:
    # [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]] -> [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
    # [[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
    # [[1, 2], [3, 4]] -> [1, 2, 4, 3]
Approach:
    1. Use four pointers to track the boundaries of the matrix.
    2. Traverse the matrix in a spiral order by moving along the boundaries.
    3. Collect the elements in a list and return it.
'''
class SpiralMatrix:
    # Function to print matrix in spiral manner
    def spiralOrder(self, matrix):
        ans = []
        
        # Number of rows
        n = len(matrix)

         # Number of columns
        m = len(matrix[0])
        
        # Initialize pointers for traversal
        top, left = 0, 0
        bottom, right = n - 1, m - 1
        
        # Traverse the matrix in spiral order
        while top <= bottom and left <= right:
            # Traverse from left to right
            for i in range(left, right + 1):
                ans.append(matrix[top][i])
            top += 1
            
            # Traverse from top to bottom
            for i in range(top, bottom + 1):
                ans.append(matrix[i][right])
            right -= 1
            
            # Traverse from right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    ans.append(matrix[bottom][i])
                bottom -= 1
            
            # Traverse from bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    ans.append(matrix[i][left])
                left += 1
        
        #Return the ans
        return ans

# Test the solution
if __name__ == "__main__":
    mat = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]
    
    # Create an instance of the SpiralMatrix class
    finder = SpiralMatrix()
    
    # Get spiral order using class method
    ans = finder.spiralOrder(mat)

    print("Elements in spiral order are:", ans)

'''
Complexity Analysis 
Time Complexity: O(N×M), as all the elements are being traversed once and there are a total of N×M elements ( M elements in each row and a total of N rows), so the time complexity will be O(N×M).

Space Complexity: O(1) as extra space to store answer is not considered.
'''