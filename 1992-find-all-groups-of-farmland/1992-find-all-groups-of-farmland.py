class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        # 0 forested, 1 farmland
        m, n = len(land), len(land[0])
        pair = [0] * 4

        def dfs(r, c):  
            if r < 0 or r >= m or c < 0 or c >= n or land[r][c] == 0:
                return
            
            pair[2] = max(pair[2], r)
            pair[3] = max(pair[3], c)
            land[r][c] = 0

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
            
        res = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    pair[:2] = [r, c]
                    dfs(r, c)
                    res.append(pair)
                    pair = [0] * 4
        
        return res