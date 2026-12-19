class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        from collections import defaultdict

        # 1. Build the adjacency list
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        # 2. DFS marks every node in one component
        visited = set()
        def dfs(node):
            if node in visited:
                return

            visited.add(node)

            for nei in adj[node]:
                dfs(nei)

        # 3. Each new DFS start is a new component
        count = 0
        for node in adj:
            if node not in visited:
                dfs(node)
                count += 1

        return count + (n - len(adj.keys()))