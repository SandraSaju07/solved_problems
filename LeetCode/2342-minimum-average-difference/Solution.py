class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        prefix = 0
        n = len(nums)
        min_diff = float("inf")
        result = 0

        for idx, num in enumerate(nums):
            prefix += num
            suffix = total - prefix

            prefix_avg = prefix // (idx + 1)
            suffix_avg = suffix // (n - idx - 1) if idx < (n - 1) else 0
            
            diff = abs(prefix_avg - suffix_avg)
            if min_diff > diff:
                min_diff = diff
                result = idx

        return result