from collections import deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        groupId = m
        for i in range(n):
            if group[i] == -1:
                group[i] = groupId
                groupId += 1

        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_adj = [set() for _ in range(groupId)]
        group_indegree = [0] * groupId

        for u in range(n):
            ug = group[u]
            for v in beforeItems[u]:
                vg = group[v]
                if vg == ug:
                    item_adj[v].append(u)
                    item_indegree[u] += 1
                else:
                    if ug not in group_adj[vg]:
                        group_adj[vg].add(ug)
                        group_indegree[ug] += 1

        def topological_sort(nodes, adj, indegree):
            result = []
            queue = deque([node for node in nodes if indegree[node] == 0])
            while queue:
                u = queue.popleft()
                result.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return result if len(result) == len(nodes) else []

        group_order = topological_sort(list(range(groupId)), group_adj, group_indegree)
        if not group_order:
            return []

        group_to_items = [[] for _ in range(groupId)]
        for i in range(n):
            group_to_items[group[i]].append(i)

        ans = []
        for g in group_order:
            items = group_to_items[g]
            if not items:
                continue
            sorted_items = topological_sort(items, item_adj, item_indegree)
            if not sorted_items:
                return []
            ans.extend(sorted_items)

        return ans if len(ans) == n else []