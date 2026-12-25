class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        
        for num in nums:
            if abs(num) > abs(first):
                first, second = num, first
            elif abs(num) > abs(second):
                second = num

        return abs(first * second) * 10**5