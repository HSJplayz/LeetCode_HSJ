from functools import cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def f(i, j, d):
            if i == n and j == m:
                return d == 0
            if i < n and s1[i].isdigit():
                return any(f(t, j, d + int(s1[i:t])) for t in range(i + 1, min(i + 3, n) + 1) if s1[i:t].isdigit())
            if j < m and s2[j].isdigit():
                return any(f(i, t, d - int(s2[j:t])) for t in range(j + 1, min(j + 3, m) + 1) if s2[j:t].isdigit())
            if d > 0:
                return j < m and f(i, j + 1, d - 1)
            if d < 0:
                return i < n and f(i + 1, j, d + 1)
            return i < n and j < m and s1[i] == s2[j] and f(i + 1, j + 1, 0)

        return f(0, 0, 0)