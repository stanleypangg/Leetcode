class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        DIRS = ((0, 1), (1, 0), (-1, 0), (0, -1))
        m, n = len(mat), len(mat[0])
        q = deque()
        visited = set()

        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    q.append((r, c))
                    visited.add((r, c))

        depth = 0
        while q:
            depth += 1
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in DIRS:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < m) and (0 <= nc < n) and (nr, nc) not in visited:
                        q.append((nr, nc))
                        mat[nr][nc] = depth
                        visited.add((nr, nc))

        return mat