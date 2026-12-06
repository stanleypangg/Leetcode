class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        DIRS = ((0, 1), (1, 0), (-1, 0), (0, -1))
        m, n = len(mat), len(mat[0])
        q = deque()

        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    q.append((r, c))
                else:
                    mat[r][c] = -1

        while q:
            r, c = q.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if (0 <= nr < m) and (0 <= nc < n) and mat[nr][nc] == -1:
                    q.append((nr, nc))
                    mat[nr][nc] = mat[r][c] + 1

        return mat