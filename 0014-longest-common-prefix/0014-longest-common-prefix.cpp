class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        const std::string first = strs[0];
        for (int i = 0; ; i++) {
            for (const std::string s : strs) {
                if (i >= s.size() || s[i] != first[i]) {
                    return first.substr(0, i);
                }
            }
        }
    }
};