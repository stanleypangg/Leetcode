class Solution {
public:
    void wallsAndGates(vector<vector<int>>& rooms) {
        constexpr int INF = 2147483647;

        std::size_t m = rooms.size();
        std::size_t n = rooms[0].size();

        std::queue<std::pair<int, int>> q;

        for (std::size_t r = 0; r < m; ++r) {
            for (std::size_t c = 0; c < n; ++c) {
                if (rooms[r][c] == 0) {
                    q.emplace(r, c);
                }
            }
        }

        int depth{};
        constexpr std::array<std::pair<int, int>, 4> DIRS = {{
            {-1, 0}, {1, 0}, {0, 1}, {0, -1}
        }};

        while (!q.empty()) {
            ++depth;
            std::size_t breadth = q.size();

            for (std::size_t i = 0; i < breadth; ++i) {
                auto [r, c] = q.front();
                q.pop();

                for (const auto& p : DIRS) {
                    int nr = r + p.first;
                    int nc = c + p.second;

                    if (
                        nr < 0 || nr >= m || nc < 0 || nc >= n || 
                        rooms[nr][nc] != INF
                    ) continue;

                    q.emplace(nr, nc);
                    rooms[nr][nc] = depth;
                }
            }
        }
    }
};