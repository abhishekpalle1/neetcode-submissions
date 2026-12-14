class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        visited = set()

        def dfs (r, c):

            # if "out of bounds" or "in bound water cell"
            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or grid[r][c] == 0
            ):
                return 1

            # if already visited
            if (r, c) in visited:
                return 0

            visited.add((r, c))

            perim = dfs(r+1, c)
            perim += dfs(r-1, c)
            perim += dfs(r, c+1)
            perim += dfs(r, c-1)

            return perim

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]:
                    return dfs(r, c)
        