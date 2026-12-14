class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        even_indices = sorted(nums[0::2])
        odd_indices = sorted(nums[1::2], reverse=True)
        
        result = [0] * len(nums)
        result[0::2] = even_indices
        result[1::2] = odd_indices
        
        return result