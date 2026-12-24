class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        for (std::size_t i = 0; i < strs[0].size(); i++) {
            for (std::size_t j = 1; j < strs.size(); j++) {
                if (i >= strs[j].size() || strs[0][i] != strs[j][i]) return strs[0].substr(0, i);
            }
        }
        return strs[0];
    }
};