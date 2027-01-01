def nextPermutation(self, nums: list[int]) -> None:
    n = len(nums)
    
    # 1. Find the first decreasing element from the right (the pivot)
    i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
        
    # 2. If a pivot exists, find the smallest element on its right that is larger than nums[i]
    if i >= 0:
        j = n - 1
        while nums[j] <= nums[i]:
            j -= 1
        # Swap them
        nums[i], nums[j] = nums[j], nums[i]
        
    # 3. Reverse the subarray to the right of the pivot
    left, right = i + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1