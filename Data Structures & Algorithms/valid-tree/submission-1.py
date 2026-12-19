class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # 1. Build the adjacency list
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()

        # 2. DFS returns False if it finds a cycle
        def dfs(node, parent):
            if node in visited:
                return False                # reached again → cycle

            visited.add(node)

            for nei in adj[node]:
                if nei == parent:
                    continue                # skip the edge we came from
                if not dfs(nei, node):
                    return False            # cycle found below → stop

            return True

        # 3. No cycle AND every node reached
        return dfs(0, -1) and len(visited) == n
        