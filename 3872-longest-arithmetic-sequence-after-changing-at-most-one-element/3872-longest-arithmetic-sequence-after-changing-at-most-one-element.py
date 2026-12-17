from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        L = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2
        R = [1] * n
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        ans = max(max(L), max(R))

        for i in range(n):
            if i > 0:
                ans = max(ans, 1 + L[i - 1])
            if i < n - 1:
                ans = max(ans, 1 + R[i + 1])
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                diff = (nums[i + 1] - nums[i - 1]) // 2
                l_len = L[i - 1] if (i - 1 >= 1 and nums[i - 1] - nums[i - 2] == diff) else 1
                r_len = R[i + 1] if (i + 1 <= n - 2 and nums[i + 2] - nums[i + 1] == diff) else 1
                ans = max(ans, l_len + 1 + r_len)

        return ans
