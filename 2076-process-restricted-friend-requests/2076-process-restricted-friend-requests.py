class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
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

        ans = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                ans.append(True)
                continue

            # Check if any restriction is violated
            possible = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    possible = False
                    break

            if possible:
                union(root_u, root_v)
                ans.append(True)
            else:
                ans.append(False)

        return ans