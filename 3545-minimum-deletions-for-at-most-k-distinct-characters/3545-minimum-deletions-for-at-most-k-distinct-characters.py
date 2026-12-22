from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = Counter(s)
        if len(counts) <= k:
            return 0
        freqs = sorted(counts.values())
        excess_count = len(freqs) - k
        return sum(freqs[:excess_count])