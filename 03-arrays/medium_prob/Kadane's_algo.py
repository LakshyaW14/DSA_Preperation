# Maximum Subarray Sum 
# Brute Force Approach 
# Three nested loop
# 
def Kadane_Algo (nums):

    # Initialize maximum sum with the smallest possible integers
    maxi = float ('-inf')
    
    # Iterate over Each starting index of subarray 
    for i in range(len(nums)):

        # Iterate over the ending index of subarray starting from i
        for j in range (i, len(nums) ):

            # To store the sum of current element
            s = 0
            #  Calculate the sum of subarray nums [i...j]
            for k in range (i, j+1):
                s += nums[k]

            # Update maxi with maximum of it's current value and the sum of the current subarray
            
            maxi = max(maxi, s)       
    return maxi 

# TC O(n^3)
# SC O(1)


#---------------------------------------------------

# Better Approach 

def Kadane_Algo_Better (nums):
    maxi =  float ('-inf')

    for i in range (len(nums)):
        s = 0
        for j in range ( i, len(nums)):
            s += nums[j]
        maxi = max (maxi, s)

    return maxi 

# TC O(N^2)
# SC O(1)

#------------------------------------------------
# Optimal Approach 
""" Kadane's Algorithm"""

# Oneline Intuition -> Simply move -> Add on element to sum, if sum is smaller, neglect the subarray


def Kadane_Algo_Optimal (nums):
    # current sum of subarray 
    s = 0
    # maximum sum
    maxi = float('-inf')

    # iterate through the array 
    for i in range (len(nums)):
        # Add the current element to the sum 
        s += nums[i]

        # Update maxi if the sum is greater 
        if s > maxi:
            maxi = s
        
        # Reset sum to 0 if it becomes negative
        if s  < 0 :
            s = 0
    # return the maximum subarray sum found
    return maxi 

# Time Complexity: O(n), where n is the number of elements in the array. We traverse the array only once.

# Space Complexity: O(1). We use a constant amount of space for variables.



#--------------------------------------------------------
# Second Variation -> Print Subarray with maximum sum 

def Kadane_second(nums):
    ans_start, ans_end = -1, -1
    s = 0
    maxi= float('-inf')

    for i in range (len(nums)):
        if s == 0:
            start = i
        
        s += nums[i]

        # Update maxi 
        if s > maxi:
            maxi = s
            ans_start= start
            ans_end = i

        # reset sum to  0 if it becomes negative
        if s < 0:
            s = 0
        
    # Return the subarray with maximum sum 
    return nums[ans_start:ans_end +1]


#--------------------------------------------------

nums = [-2,1, -3, -4, -1, -2, 1, 5, 4]
nums2 = [2, 3, 5, -2, 7, -4]
# print(Kadane_Algo(nums))
# print(Kadane_Algo_Better(nums))
print(Kadane_Algo_Optimal(nums2))
# print(Kadane_second(nums))