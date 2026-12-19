class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        from collections import defaultdict

        adjList = defaultdict(list)
        for a, b in edges:
            adjList[a].append(b)
            adjList[b].append(a)

        visited = set()
        def dfs(node):
            if node in visited:
                return

            visited.add(node)

            for nei in adjList[node]:
                dfs(nei)


        count = 0
        for node in adjList:
            if node not in visited:
                dfs(node)
                count += 1

        return count + (n - len(adjList.keys()))