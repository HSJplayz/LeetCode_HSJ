class Solution:
    def oddString(self, words: list[str]) -> str:
        def get_diff(word: str) -> tuple:
            return tuple(ord(word[i+1]) - ord(word[i]) for i in range(len(word) - 1))
        
        diffs = [get_diff(word) for word in words]
        
        # The majority difference array should match either diffs[0] or diffs[1]
        common_diff = diffs[0] if diffs[0] == diffs[1] or diffs[0] == diffs[2] else diffs[1]
        
        for i, diff in enumerate(diffs):
            if diff != common_diff:
                return words[i]
        
        return ""   