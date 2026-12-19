class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        m, n = len(grid1), len(grid1[0])
        DIRS = ((0, 1), (1, 0), (-1, 0), (0, -1))

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or grid2[r][c] == 0:
                return True

            grid2[r][c] = 0
            
            is_sub = grid1[r][c] == 1
            for dr, dc in DIRS:
                is_sub &= dfs(r + dr, c + dc)
            
            return is_sub

        res = 0

        for r in range(m):
            for c in range(n):
                if grid1[r][c] == 1 and grid2[r][c] == 1:
                    if dfs(r, c):
                        res += 1
        
        return res