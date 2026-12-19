class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        zeros = 0
        
        for i in range(n):
            cur = nums[i]
            if cur == 0:
                zeros += 1
            else:
                nums[i - zeros] = cur
        
        for i in range(n - zeros, n):
            nums[i] = 0