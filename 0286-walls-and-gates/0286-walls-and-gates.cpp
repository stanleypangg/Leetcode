class Solution {
public:
    void wallsAndGates(vector<vector<int>>& rooms) {
        constexpr int INF = 2147483647;
        constexpr std::array<std::pair<int, int>, 4> DIRS = {{
            {-1, 0}, {1, 0}, {0, 1}, {0, -1}
        }};

        int m = static_cast<int>(rooms.size());
        int n = static_cast<int>(rooms[0].size());

        std::queue<std::pair<int, int>> q;

        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (rooms[r][c] == 0) {
                    q.emplace(r, c);
                }
            }
        }

        int depth{};

        while (!q.empty()) {
            auto [r, c] = q.front();
            q.pop();

            for (const auto& [dr, dc] : DIRS) {
                int nr = r + dr;
                int nc = c + dc;

                if (
                    nr < 0 || nr >= m || nc < 0 || nc >= n || 
                    rooms[nr][nc] != INF
                ) continue;

                q.emplace(nr, nc);
                rooms[nr][nc] = rooms[r][c] + 1;
            }
        }
    }
};