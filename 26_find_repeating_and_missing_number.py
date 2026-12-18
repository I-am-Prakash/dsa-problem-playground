'''
Title: Find the Repeating and Missing Number
Description: Implementation of four approaches to find the repeating and missing number in an array of size n

test Cases:
    # nums = [3, 1, 2, 5, 4, 6, 7, 5] -> [5, 8]
    # nums = [1, 2, 3, 5, 5, 6, 7, 8] -> [5, 4]
    # nums = [1, 2, 3, 4, 5, 6, 8, 8, 9] -> [8, 7]
    # Edge case: nums = [1, 2, 3, 4, 5] -> [-1, -1]

Approaches:
    1. Brute Force : 
        - Use a nested loop to count occurrences of every element between 1 to N. 
        - If an element occurs twice, it is the repeating number. 
        - If an element does not occur, it is the missing number.
    2. Better Approach :
        - Use a hash array to count occurrences of every element between 1 to N.
        - If an element occurs twice, it is the repeating number.
        - If an element does not occur, it is the missing number.
    3. Optimized_01 :
        - Use the formula for the sum of the first N natural numbers and 
        - the sum of squares of the first N natural numbers to find the repeating and missing numbers.
    4. Optimized_02 :
        - Use XOR operation to find the repeating and missing numbers.
        - XOR all numbers from 1 to N and XOR all elements in the array. 
        - The result of XORing these two results will give the XOR of the repeating and missing numbers.
        - Use the rightmost set bit to differentiate between the repeating and missing numbers.     
'''


class BruteForce:
    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):
        
        # Size of the array
        n = len(nums)
        repeating, missing = -1, -1

        # Find the repeating and missing number:
        for i in range(1, n + 1):
            
            # Count the occurrences:
            cnt = 0
            
            for j in range(n):
                if nums[j] == i:
                    cnt += 1

            # Check if i is repeating or missing
            if cnt == 2:
                repeating = i
            elif cnt == 0:
                missing = i

            # If both repeating and missing
            # are found, break out of loop
            if repeating != -1 and missing != -1:
                break
        
        # Return [repeating, missing]
        return [repeating, missing]


if __name__ == "__main__":
    nums = [3, 1, 2, 5, 4, 6, 7, 5]
    
    # Create an instance of Solution class
    sol = BruteForce()

    result = sol.findMissingRepeatingNumbers(nums)
    
    # Print the repeating and missing numbers found
    print(f"Brute Force - The repeating and missing numbers are: {{{result[0]}, {result[1]}}}")

'''
Complexity Analysis 
Time Complexity: O(N2), where N is the size of the array. 
Since we are using nested loops to count occurrences of every element between 1 to N.

Space Complexity: O(1) as no extra space is used.
'''

class BetterApproach:
    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):
        
        # Size of the array
        n = len(nums)
        
        # Hash array to count occurrences
        hash = [0] * (n + 1)
        
        # Update the hash array:
        for num in nums:
            hash[num] += 1

        repeating = -1
        missing = -1
        
        # Find the repeating and missing number:
        for i in range(1, n + 1):
            if hash[i] == 2:
                repeating = i
            elif hash[i] == 0:
                missing = i

            """ If both repeating and missing
            are found, break out of loop"""
            if repeating != -1 and missing != -1:
                break
        
        # Return [repeating, missing]
        return [repeating, missing]

if __name__ == "__main__":
    nums = [3, 1, 2, 5, 4, 6, 7, 5]
    
    # Create an instance of Solution class
    sol = BetterApproach()
    
    result = sol.findMissingRepeatingNumbers(nums)
    
    # Print the repeating and missing numbers found
    print(f"Better Approach - The repeating and missing numbers are: {{{result[0]}, {result[1]}}}")

'''
Complexity Analysis 
Time Complexity: O(2*N), for using two loops each running for N times, where N is the size of the array.

Space Complexity: O(N) for using a hash array.
'''

class Optimized_01:
    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):
        
        # Size of the array
        n = len(nums)

        # Sum of first n natural numbers
        SN = (n * (n + 1)) // 2

        # Sum of squares of first n natural numbers
        S2N = (n * (n + 1) * (2 * n + 1)) // 6

        """ Calculate actual sum (S) and sum 
            of squares (S2) of array elements """
        S = 0
        S2 = 0
        for num in nums:
            S += num
            S2 += num * num

        # Compute the difference values
        val1 = S - SN

        # S2 - S2n = X^2 - Y^2
        val2 = S2 - S2N

        # Calculate X + Y using X + Y = (X^2 - Y^2) / (X - Y)
        val2 = val2 // val1

        """ Calculate X and Y from X + Y and X - Y
            X = ((X + Y) + (X - Y)) / 2
            Y = X - (X - Y) """
        x = (val1 + val2) // 2
        y = x - val1

        # Return the results as [repeating, missing]
        return [int(x), int(y)]

nums = [3, 1, 2, 5, 4, 6, 7, 5]

# Create an instance of Solution class
sol = Optimized_01()

result = sol.findMissingRepeatingNumbers(nums)

# Print the repeating and missing numbers found
print(f"Optimized Approach 01 - The repeating and missing numbers are: {{{result[0]}, {result[1]}}}")

'''
Complexity Analysis 
Time Complexity: O(N), as a single loop is used, where N is the size of the given array.

Space Complexity: O(1) no extra space is used.
'''

class Optimized_02:
    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):
        
        # size of the array
        n = len(nums)

        xr = 0

        for i in range(n):
            # XOR of all elements in nums
            xr = xr ^ nums[i] 
            
            # XOR of numbers from 1 to n
            xr = xr ^ (i + 1)  

        # Get the rightmost set bit in xr
        number = (xr & ~(xr - 1))

        # Group the numbers based on the differentiating bit
        # Number that falls into the 0 group
        zero = 0 
        
        # Number that falls into the 1 group
        one = 0  

        for i in range(n):
            """ Check if nums[i] belongs to the 1 group
             based on the differentiating bit"""
            if (nums[i] & number) != 0:
                
                # XOR operation to find numbers in the 1 group
                one = one ^ nums[i]
                
            else:
                # XOR operation to find numbers in the 0 group
                zero = zero ^ nums[i]

        # Group numbers from 1 to n based on differentiating bit
        for i in range(1, n + 1):
            
            # Check if i belongs to the 1 group 
            # based on the differentiating bit
            if (i & number) != 0:
                # XOR operation to find numbers in the 1 group
                one = one ^ i
                
            else:
                # XOR operation to find numbers in the 0 group
                zero = zero ^ i

        # Count occurrences of zero in nums
        cnt = 0

        for i in range(n):
            if nums[i] == zero:
                cnt += 1

        if cnt == 2:
            """ zero is the repeating number,
             one is the missing number"""
            return [zero, one]

        """ one is the repeating number, 
        zero is the missing number"""
        return [one, zero]

if __name__ == "__main__":
    nums = [3, 1, 2, 5, 4, 6, 7, 5]
    
    # Create an instance of Solution class
    sol = Optimized_02()

    result = sol.findMissingRepeatingNumbers(nums)

    # Print the repeating and missing numbers found
    print(f"Optimized Approach 02 - The repeating and missing numbers are: {{{result[0]}, {result[1]}}}")

'''
Complexity Analysis 
Time Complexity: O(N), using only one loop running for N times, where N is the size of the given array.

Space Complexity: O(1) no extra space is used.
'''

