class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {val: i for i, val in enumerate(nums)}
        
        for u, v in operations:
            idx = pos[u]
            nums[idx] = v
            pos[v] = idx
            del pos[u]
            
        return nums