class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        visited = set()

        def dfs(r, c):
            # out of bounds / water cell
            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or grid[r][c] == 0
            ):
                return 0

            # if already visited
            if (r, c) in visited:
                return 0

            visited.add((r, c))

            area = 1

            area += dfs(r+1, c)
            area += dfs(r-1, c)
            area += dfs(r, c+1)
            area += dfs(r, c-1)

            return area

        maxArea = 0
        for r in range(rows):
            for c in range(cols):
                # when an unvisited land cell is found, we start dfs
                if grid[r][c] == 1 and (r, c) not in visited:
                    area = dfs(r, c)
                    maxArea = max(maxArea, area)

        return maxArea
        