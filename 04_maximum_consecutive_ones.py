''' This program finds the maximum number of consecutive 1s in a binary array.
Test Cases
    # [1,1,0,1,1,1] -> 3
    # [1,0,1,1,0,1] -> 2
    # [0,0,0,0] -> 0
    # [] -> 0
    # [1,1,1,1] -> 4 

    Approach: Single Traversal
'''
class Solution:
    def findMaxConsecutiveOnes(self, nums):
        ''' Initialize count and max_count 
              to track current and maximum consecutive 1s '''
        cnt = 0
        maxi = 0

        # Traverse the array
        for num in nums:
            # If the current element is 1, increment the count
            if num == 1:
                cnt += 1

                # Update maxi if current count is greater than maxi
                maxi = max(maxi, cnt)

            else:
                # If the current element is 0, reset the count
                cnt = 0

        # Return the maximum count of consecutive 1s
        return maxi

# Main function
if __name__ == "__main__":
   
    nums = [1, 1, 0, 1, 1, 1]

    # Create an instance of the Solution class
    sol = Solution()

    # Find and print the maximum consecutive 1s
    ans = sol.findMaxConsecutiveOnes(nums)
    print("The maximum consecutive 1's are", ans)