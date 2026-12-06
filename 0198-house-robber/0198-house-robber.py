class Solution:
    def rob(self, nums: list[int]) -> int:
        one = two = 0
        for n in nums:
            one, two = max(one, two + n), one
        return one