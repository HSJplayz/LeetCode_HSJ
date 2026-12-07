class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n=len(hamsters)
        h=list(hamsters)
        buckets=0

        for i in range(n):
            if h[i]=='H':
                if i>0 and h[i-1]=='X':
                    continue
                elif i+1<n and h[i+1]=='.':
                    buckets+=1
                    h[i+1]='X'
                elif i>0 and h[i-1]=='.':
                    buckets+=1
                    h[i-1]='X'
                else:
                    return -1

        return buckets