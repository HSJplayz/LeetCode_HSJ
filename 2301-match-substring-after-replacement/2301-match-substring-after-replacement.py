from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed=defaultdict(set)
        for i in range(len(sub)):
            allowed[sub[i]].add(sub[i])
        for old,new in mappings:
            allowed[old].add(new)
        n=len(s)
        m=len(sub)
        for i in range(n-m+1):
            match=True
            for j in range(m):
                if s[i+j] not in allowed[sub[j]]:
                    match=False
                    break
            if match:
                return True
        return False