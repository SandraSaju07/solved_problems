class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idx_dct = {}

        for idx, ele in enumerate(nums):
            idx_dct[ele] = idx

        for x, y in operations:
            idx = idx_dct[x]
            nums[idx] = y
            idx_dct[y] = idx

        return nums