class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows, cols = len(board), len(board[0])
        visited = set()

        def dfs(r, c):
            # out of bounds
            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or board[r][c] == 'X'
                or (r, c) in visited
            ):
                return

            visited.add((r, c))

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for r in range(rows):
            for c in range(cols):
                if (
                    (r == 0 or c == 0 or r == rows-1 or c == cols-1) 
                    and board[r][c] == 'O' 
                    and (r, c) not in visited
                ):
                    dfs(r, c)
        
        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited:
                    board[r][c] = 'X'

