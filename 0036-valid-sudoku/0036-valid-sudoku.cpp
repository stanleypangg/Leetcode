class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        bool rows[9][9]{};
        bool cols[9][9]{};
        bool boxes[9][9]{};

        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c] == '.') continue;

                const int idx = board[r][c] - '1';
                const int box = (r / 3) * 3 + (c / 3);

                if (rows[r][idx] || cols[c][idx] || boxes[box][idx]) {
                    return false;
                }

                rows[r][idx] = true;
                cols[c][idx] = true;
                boxes[box][idx] = true;
            }
        }
        return true;
    }
};