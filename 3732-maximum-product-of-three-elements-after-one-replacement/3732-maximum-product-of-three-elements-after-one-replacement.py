from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        max_val = 100_000

        pairs = [
            (nums[0], nums[1]),
            (nums[-1], nums[-2]),
            (nums[0], nums[-1]),
        ]

        return max(abs(a * b) * max_val for a, b in pairs)