class Solution:
    def appealSum(self, s: str) -> int:
        last_occurrence = {}
        total_appeal = 0
        current_appeal = 0
        
        for i, char in enumerate(s):
            last_idx = last_occurrence.get(char, -1)
            current_appeal += (i - last_idx)
            total_appeal += current_appeal
            last_occurrence[char] = i
            
        return total_appeal