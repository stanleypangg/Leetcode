class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix, postfix = 0, sum(nums)
        
        for i, c in enumerate(nums):
            if prefix == postfix - c:
                return i
            
            prefix += c
            postfix -= c
        
        return -1