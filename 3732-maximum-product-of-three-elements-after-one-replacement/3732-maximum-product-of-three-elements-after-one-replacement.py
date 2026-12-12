class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = float('-inf')

        for n in nums:
            n = abs(n)
            if n >= first:
                first, second = n, first
            elif n > second:
                second = n
        
        return abs(10 ** 5 * first * second)