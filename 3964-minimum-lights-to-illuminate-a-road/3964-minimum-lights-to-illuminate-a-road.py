class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        covered_max = [-1] * n
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                covered_max[left] = max(covered_max[left], right)
        ans = 0
        i = 0
        current_max_coverage = -1
        max_reach = -1
        for j in range(n):
            if covered_max[j] != -1:
                max_reach = max(max_reach, covered_max[j])
            covered_max[j] = max_reach
        covered_end = -1
        i = 0
        while i < n:
            if covered_max[i] > covered_end:
                covered_end = covered_max[i]
            if covered_end >= i:
                i = covered_end + 1
            else:
                bulb_pos = min(n - 1, i + 1)
                new_end = bulb_pos + 1
                ans += 1
                covered_end = new_end
                i = covered_end + 1 
        return ans