class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(i):
            path = []
            while parent[i] != i:
                path.append(i)
                i = parent[i]
            for node in path:
                parent[node] = i
            return i

        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for a, b in pairs:
            union(a, b)

        from collections import defaultdict
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)

        res = list(s)
        for root, indices in components.items():
            chars = sorted([s[i] for i in indices])
            indices.sort()
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)