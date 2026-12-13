'''
This code provides three implementations to find the missing number in an array containing numbers from 0 to N, where one number is missing.

test Cases:
    # [0,1,2,4] -> 3
    # [3,0,1] -> 2
    # [9,6,4,2,3,5,7,0,1] -> 8
    # [0] -> 1


Approaches:
    1. Brute Force : Use a linear search to check for each number from 0 to N if it is present in the array. If a number is not found, return that number as the missing number.

    2. Better Approach : Use a frequency array to count occurrences of each number. The index with a frequency of 0 is the missing number.

    3. Optimized_01 : Use the formula for the sum of the first N natural numbers to find the missing number by subtracting the sum of the array from the expected sum. 

    4. Optimized_02 : Use XOR operation to find the missing number. XOR all numbers from 1 to N and XOR all elements in the array. The result of XORing these two results will give the missing number.
'''

class BruteForce:
    # Function to find the missing number
    def missingNumber(self, nums):
        # Calculate N from the length of nums
        N = len(nums) 
        
        # Outer loop that runs from 0 to N
        for i in range(0, N+1):
            """ Flag variable to check 
            if an element exists"""
            flag = 0
            
            """ Search for the element
            using linear search"""
            for num in nums:
                if num == i:
                    # i is present in the array
                    flag = 1
                    break
            
            """ Check if the element 
            is missing (flag == 0)"""
            if flag == 0:
                return i
        
        """ The following line will never 
        execute, it is just to avoid warnings"""
        return -1

# Main function to test the implementation
if __name__ == "__main__":
    nums = [0,1, 2, 4]
    
    # Create an instance of the Solution class
    solution = BruteForce()
    
    # Call the missingNumber method to find the missing number
    ans = solution.missingNumber(nums)
    
    print(f"Brute Force - The missing number is: {ans}")

'''
Complexity Analysis 
Time Complexity: O(N^2), where N is the size of the array. In the worst case i.e. if the missing number is N itself, the outer loop will run for N times, and for every single number the inner loop will also run for approximately N times. So, the total time complexity will be O(N^2).

Space Complexity: O(1) , as no extra space is used.
'''


class BetterApproach:
    # Function to find the missing number
    def missingNumber(self, nums) :
        N = len(nums) 
        
        # Array to store frequencies, initialized to 0
        freq = [0] * (N + 1)
        
        # Storing the frequencies in the array
        for num in nums:
            freq[num] += 1
        
        # Checking the frequencies for numbers 0 to N
        for i in range(0, N + 1):
            if freq[i] == 0:
                return i
        
        """ This line will never execute,
        it is just to avoid warnings"""
        return -1

# Main function to test the implementation
if __name__ == "__main__":
    nums = [0,1, 2, 4]
    
    # Create an instance of the Solution class
    solution = BetterApproach()
    
    """ Call the missingNumber method 
    to find the missing number"""
    ans = solution.missingNumber(nums)
    
    print(f"Better Approach - The missing number is: {ans}")

'''
Complexity Analysis 
Time Complexity: O(N) + O(N) ~ O(2N), where N is size of the array + 1. For storing the frequencies in the hash array, the program takes O(N) time complexity and for checking the frequencies in the second step again O(N) is required. So, the total time complexity is O(N) + O(N)

Space Complexity: O(N) where N is size of the array + 1, as extra hash space is used.
'''


class Optimized_01:
    # Function to find the missing number
    def missingNumber(self, nums):
        # Calculate N from the length of nums
        N = len(nums) 
        
        # Summation of first N natural numbers
        sum1 = (N * (N + 1)) // 2
        
        # Summation of all elements in nums
        sum2 = sum(nums)
        
        # Calculate the missing number
        missingNum = sum1 - sum2
        
        # Return the missing number
        return missingNum

if __name__ == "__main__":
    # Example list with missing number
    nums = [0,1, 2, 4]
    
    # Create an instance of the Solution class
    solution = Optimized_01()
    
    """ Call the missingNumber method
    to find the missing number"""
    ans = solution.missingNumber(nums)
    
    print(f"Optimized_01 - The missing number is: {ans}")

'''
Complexity Analysis
Time Complexity: O(N) where N is size of array, to compute the sum of the array elements.

Space Complexity: O(1) as no extra space is used.
'''

class Optimized_02:
    # Function to find the missing number
    def missingNumber(self, nums):
        xor1 = 0
        xor2 = 0

        # Calculate XOR of all array elements
        for i in range(len(nums)):
            xor1 ^= (i + 1)  # XOR up to [1...N]
            xor2 ^= nums[i]  # XOR of array elements

        # XOR of xor1 and xor2 gives missing number
        return xor1 ^ xor2

# Main function to test the implementation
if __name__ == "__main__":
    nums = [1, 2, 4, 0]
    
    # Create an instance of the Solution class
    solution = Optimized_02()
    
    """ Call the missingNumber method
    to find the missing number"""
    ans = solution.missingNumber(nums)
    
    print(f"Optimized_02 - The missing number is: {ans}")

'''
Complexity Analysis
Time Complexity: O(N) for getting the sum of the array elements, where N is the size of the array.

Space Complexity: O(1) as no extra space is used.
'''